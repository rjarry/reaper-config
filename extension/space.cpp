// SPDX-License-Identifier: GPL-3.0-or-later
// Send the space bar to REAPER when a plugin window is focused. The interface of a
// plugin is an X11 window from another client, which gets all keys: REAPER never sees
// them. This uses its own connection in a thread that sleeps until a window appears in
// one of REAPER or the space bar is pressed.

#include <cstdio>
#include <cstdlib>
#include <poll.h>
#include <set>
#include <sys/eventfd.h>
#include <thread>
#include <unistd.h>

#include <xcb/xcb.h>

#include "logic.h"

#define XK_space 0x20
#define DEPTH 4 // the windows of plugins are not deeper than this

static xcb_connection_t *conn;
static std::thread thread;
static int stop_fd = -1;
static HWND main_window;
static uint32_t client_mask; // the bits of a window id that tell its client
static uint32_t reaper_client;
static xcb_keycode_t space;
static std::set<xcb_window_t> grabbed;

static bool is_reaper(xcb_window_t window)
{
	return (window & client_mask) == reaper_client;
}

static uint32_t window_pid(xcb_window_t window, xcb_atom_t atom)
{
	uint32_t pid = 0;
	auto cookie = xcb_get_property(conn, 0, window, atom, XCB_ATOM_CARDINAL, 0, 1);
	if (auto *reply = xcb_get_property_reply(conn, cookie, NULL)) {
		if (xcb_get_property_value_length(reply) == sizeof(pid))
			pid = *(uint32_t *)xcb_get_property_value(reply);
		free(reply);
	}
	return pid;
}

static void grab(xcb_window_t window)
{
	static const uint16_t locks[] = {
		0,
		XCB_MOD_MASK_LOCK,
		XCB_MOD_MASK_2,
		XCB_MOD_MASK_LOCK | XCB_MOD_MASK_2,
	};

	if (!grabbed.insert(window).second)
		return;
	for (uint16_t lock : locks)
		xcb_grab_key(conn, 0, window, lock, space, XCB_GRAB_MODE_ASYNC, XCB_GRAB_MODE_ASYNC);
}

// Follow the windows that are created in this one, and take the space bar of its top
// level window if one belongs to another client. Errors are ignored: windows can close
// at any time.
static void watch(xcb_window_t window, xcb_window_t top, int depth)
{
	const uint32_t mask = XCB_EVENT_MASK_SUBSTRUCTURE_NOTIFY;

	if (!is_reaper(window)) {
		grab(top);
		return;
	}
	xcb_change_window_attributes(conn, window, XCB_CW_EVENT_MASK, &mask);
	if (!depth)
		return;
	auto *tree = xcb_query_tree_reply(conn, xcb_query_tree(conn, window), NULL);
	if (!tree)
		return;
	for (int i = 0; i < xcb_query_tree_children_length(tree); i++)
		watch(xcb_query_tree_children(tree)[i], top, depth - 1);
	free(tree);
}

static xcb_window_t top_level(xcb_window_t window, xcb_window_t root)
{
	while (true) {
		auto *tree = xcb_query_tree_reply(conn, xcb_query_tree(conn, window), NULL);
		if (!tree)
			return 0;
		xcb_window_t parent = tree->parent;
		free(tree);
		if (parent == root || !parent)
			return parent ? window : 0;
		window = parent;
	}
}

static xcb_keycode_t find_space()
{
	const xcb_setup_t *setup = xcb_get_setup(conn);
	int count = setup->max_keycode - setup->min_keycode + 1;
	xcb_keycode_t found = 0;

	auto cookie = xcb_get_keyboard_mapping(conn, setup->min_keycode, count);
	auto *map = xcb_get_keyboard_mapping_reply(conn, cookie, NULL);
	if (!map)
		return 0;
	for (int i = 0; i < count && !found; i++) {
		if (xcb_get_keyboard_mapping_keysyms(map)[i * map->keysyms_per_keycode] == XK_space)
			found = setup->min_keycode + i;
	}
	free(map);
	return found;
}

static xcb_atom_t pid_atom()
{
	xcb_atom_t atom = 0;
	auto cookie = xcb_intern_atom(conn, 0, 11, "_NET_WM_PID");
	if (auto *reply = xcb_intern_atom_reply(conn, cookie, NULL)) {
		atom = reply->atom;
		free(reply);
	}
	return atom;
}

static void on_window(xcb_window_t parent, xcb_window_t window, xcb_window_t root, xcb_atom_t atom)
{
	if (parent != root) {
		if (xcb_window_t top = top_level(parent, root))
			watch(window, top, DEPTH);
		return;
	}
	// the first window of REAPER tells which client it is
	if (!reaper_client && window_pid(window, atom) == (uint32_t)getpid())
		reaper_client = window & client_mask;
	if (reaper_client && is_reaper(window))
		watch(window, window, DEPTH);
}

static void run()
{
	xcb_window_t root = xcb_setup_roots_iterator(xcb_get_setup(conn)).data->root;
	const uint32_t mask = XCB_EVENT_MASK_SUBSTRUCTURE_NOTIFY;
	xcb_atom_t atom = pid_atom();
	xcb_timestamp_t released = 0;

	client_mask = ~xcb_get_setup(conn)->resource_id_mask;
	space = find_space();
	xcb_change_window_attributes(conn, root, XCB_CW_EVENT_MASK, &mask);
	if (auto *tree = xcb_query_tree_reply(conn, xcb_query_tree(conn, root), NULL)) {
		for (int i = 0; i < xcb_query_tree_children_length(tree); i++)
			on_window(root, xcb_query_tree_children(tree)[i], root, atom);
		free(tree);
	}
	xcb_flush(conn);

	pollfd fds[] = {{xcb_get_file_descriptor(conn), POLLIN, 0}, {stop_fd, POLLIN, 0}};
	while (!xcb_connection_has_error(conn)) {
		while (auto *event = xcb_poll_for_event(conn)) {
			switch (event->response_type & 0x7f) {
			case XCB_MAP_NOTIFY: {
				auto *e = (xcb_map_notify_event_t *)event;
				on_window(e->event, e->window, root, atom);
				break;
			}
			case XCB_CREATE_NOTIFY: {
				auto *e = (xcb_create_notify_event_t *)event;
				if (e->parent != root)
					on_window(e->parent, e->window, root, atom);
				break;
			}
			case XCB_REPARENT_NOTIFY: {
				auto *e = (xcb_reparent_notify_event_t *)event;
				if (e->parent != root)
					on_window(e->parent, e->window, root, atom);
				break;
			}
			case XCB_DESTROY_NOTIFY:
				grabbed.erase(((xcb_destroy_notify_event_t *)event)->window);
				break;
			case XCB_KEY_RELEASE:
				released = ((xcb_key_release_event_t *)event)->time;
				break;
			case XCB_KEY_PRESS:
				// released and pressed at the same time: the key is held
				if (((xcb_key_press_event_t *)event)->time != released)
					PostMessage(main_window, MSG_SPACE, 0, 0);
				break;
			}
			free(event);
		}
		xcb_flush(conn);
		poll(fds, 2, -1);
		if (fds[1].revents)
			break;
	}
}

void space_start()
{
	conn = xcb_connect(NULL, NULL);
	if (xcb_connection_has_error(conn)) {
		fprintf(stderr, "reaper_logic: cannot connect to X11\n");
		xcb_disconnect(conn);
		conn = NULL;
		return;
	}
	main_window = GetMainHwnd();
	stop_fd = eventfd(0, EFD_CLOEXEC);
	thread = std::thread(run);
}

void space_stop()
{
	if (!conn)
		return;
	eventfd_write(stop_fd, 1);
	thread.join();
	close(stop_fd);
	xcb_disconnect(conn);
	conn = NULL;
}
