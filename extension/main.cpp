// SPDX-License-Identifier: GPL-3.0-or-later

#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>

#define REAPERAPI_IMPLEMENT
#include "logic.h"

static std::map<HWND, WNDPROC> hooks;
static bool update_posted;
static UINT_PTR timer;

void hook_window(HWND hwnd, WNDPROC proc)
{
	hooks[hwnd] = (WNDPROC)SetWindowLong(hwnd, GWL_WNDPROC, (LONG_PTR)proc);
}

bool is_hooked(HWND hwnd)
{
	return hooks.count(hwnd) > 0;
}

LRESULT reaper_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	auto hook = hooks.find(hwnd);
	if (hook == hooks.end())
		return DefWindowProc(hwnd, msg, w, l);
	WNDPROC proc = hook->second;
	if (msg == WM_DESTROY)
		hooks.erase(hook);
	return proc(hwnd, msg, w, l);
}

HWND find_child(HWND parent, int id, const char *class_name)
{
	char name[64];

	for (HWND h = GetWindow(parent, GW_CHILD); h; h = GetWindow(h, GW_HWNDNEXT)) {
		if ((!id || GetWindowLong(h, GWL_ID) == id)
			&& (!class_name
				|| (GetClassName(h, name, sizeof(name)) && !strcmp(name, class_name))))
			return h;
		if (HWND found = find_child(h, id, class_name))
			return found;
	}
	return NULL;
}

int scaled(double size)
{
	char value[32] = "";

	get_config_var_string("uiscale", value, sizeof(value));
	double scale = atof(value);
	if (scale <= 0)
		scale = 1;
	return size * scale * SWELL_GetScaling256() / 256 + 1e-6;
}

bool same_project(char (&last)[4096])
{
	char file[4000] = "", current[4096];
	ReaProject *project = EnumProjects(-1, file, sizeof(file));

	snprintf(current, sizeof(current), "%p %s", (void *)project, file);
	bool same = !strcmp(current, last);
	strcpy(last, current);
	return same;
}

static void update()
{
	static int last_count = -1;
	static char last_project[4096];
	int count = GetProjectStateChangeCount(NULL);
	bool changed = !same_project(last_project) || count != last_count;

	last_count = count;
	ruler_update(changed);
	loop_update();
	inspector_update(changed);
	piano_roll_update();
	add_button_update();
}

void post_update()
{
	if (!update_posted)
		update_posted = PostMessage(GetMainHwnd(), MSG_UPDATE, 0, 0);
}

static LRESULT main_proc(HWND hwnd, UINT msg, WPARAM w, LPARAM l)
{
	if (msg == MSG_UPDATE) {
		update_posted = false;
		update();
		return 0;
	}
	if (msg == MSG_SPACE) {
		// the action of the shortcut, whatever it is
		MSG key = {hwnd, WM_KEYDOWN, VK_SPACE, FVIRTKEY, 0, {0, 0}};
		kbd_translateAccelerator(hwnd, &key, SectionFromUniqueID(0));
		return 0;
	}
	return reaper_proc(hwnd, msg, w, l);
}

class Events : public IReaperControlSurface {
public:
	const char *GetTypeString() override { return ""; }
	const char *GetDescString() override { return ""; }
	const char *GetConfigString() override { return ""; }
	void SetTrackListChange() override { post_update(); }
	void SetSurfaceSelected(MediaTrack *, bool) override { post_update(); }
	void SetRepeatState(bool) override { post_update(); }
	int Extended(int call, void *, void *, void *) override
	{
		if (call == CSURF_EXT_SETPROJECTMARKERCHANGE || call == CSURF_EXT_SETBPMANDPLAYRATE)
			post_update();
		return 0;
	}
};

static Events events;

static void after_action(KbdSectionInfo *, int, int, int, int, HWND, ReaProject *)
{
	post_update();
}

// REAPER does not tell when it creates a window or when a project is changed by other
// means than an action. Nothing is done if there is no change.
static void on_timer(HWND, UINT, UINT_PTR, DWORD)
{
	update();
}

extern "C" REAPER_PLUGIN_DLL_EXPORT int
REAPER_PLUGIN_ENTRYPOINT(REAPER_PLUGIN_HINSTANCE, reaper_plugin_info_t *info)
{
	if (!info) {
		KillTimer(NULL, timer);
		space_stop();
		piano_roll_stop();
		ruler_stop();
		for (auto &[hwnd, proc] : hooks)
			SetWindowLong(hwnd, GWL_WNDPROC, (LONG_PTR)proc);
		hooks.clear();
		return 0;
	}
	if (info->caller_version != REAPER_PLUGIN_VERSION || REAPERAPI_LoadAPI(info->GetFunc)) {
		fprintf(stderr, "reaper_logic: this version of REAPER is not supported\n");
		return 0;
	}
	info->Register("csurf_inst", &events);
	info->Register("hookpostcommand2", (void *)after_action);
	hook_window(GetMainHwnd(), main_proc);
	timer = SetTimer(NULL, 0, 250, on_timer);
	space_start();
	// tells __startup.lua not to start the scripts that do the same
	SetExtState("reaper_logic", "loaded", "1", false);
	return 1;
}
