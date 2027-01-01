// SPDX-License-Identifier: GPL-3.0-or-later
// Changes to REAPER that make it behave like Logic Pro.

#pragma once

#include <swell/swell.h>
// macros that hide the functions of the standard library
#undef min
#undef max

#define REAPERAPI_MINIMAL
#define REAPERAPI_WANT_CountTempoTimeSigMarkers
#define REAPERAPI_WANT_CountTracks
#define REAPERAPI_WANT_DockGetPosition
#define REAPERAPI_WANT_DockIsChildOfDock
#define REAPERAPI_WANT_EnumProjects
#define REAPERAPI_WANT_FindTempoTimeSigMarker
#define REAPERAPI_WANT_FreeHeapPtr
#define REAPERAPI_WANT_GetConfigWantsDock
#define REAPERAPI_WANT_GetCursorPositionEx
#define REAPERAPI_WANT_GetExePath
#define REAPERAPI_WANT_GetHZoomLevel
#define REAPERAPI_WANT_GetMainHwnd
#define REAPERAPI_WANT_GetMasterTrack
#define REAPERAPI_WANT_GetMasterTrackVisibility
#define REAPERAPI_WANT_GetMediaItemInfo_Value
#define REAPERAPI_WANT_GetMediaItemTake_Item
#define REAPERAPI_WANT_GetMediaItemTake_Source
#define REAPERAPI_WANT_GetMediaItemTake_Track
#define REAPERAPI_WANT_GetMediaSourceLength
#define REAPERAPI_WANT_GetMediaTrackInfo_Value
#define REAPERAPI_WANT_GetNumRegionsOrMarkers
#define REAPERAPI_WANT_GetParentTrack
#define REAPERAPI_WANT_GetProjectStateChangeCount
#define REAPERAPI_WANT_GetRegionOrMarker
#define REAPERAPI_WANT_GetRegionOrMarkerInfo_Value
#define REAPERAPI_WANT_GetResourcePath
#define REAPERAPI_WANT_GetSelectedTrack
#define REAPERAPI_WANT_GetSetMediaItemTakeInfo_String
#define REAPERAPI_WANT_GetSetObjectState
#define REAPERAPI_WANT_GetSetProjectInfo
#define REAPERAPI_WANT_GetSetRepeat
#define REAPERAPI_WANT_GetSet_ArrangeView2
#define REAPERAPI_WANT_GetSet_LoopTimeRange2
#define REAPERAPI_WANT_GetTempoTimeSigMarker
#define REAPERAPI_WANT_GetThingFromPoint
#define REAPERAPI_WANT_GetToggleCommandState
#define REAPERAPI_WANT_GetTrack
#define REAPERAPI_WANT_GetTrackNumSends
#define REAPERAPI_WANT_GetTrackSendInfo_Value
#define REAPERAPI_WANT_MIDIEditor_GetActive
#define REAPERAPI_WANT_MIDIEditor_GetSetting_int
#define REAPERAPI_WANT_MIDIEditor_GetTake
#define REAPERAPI_WANT_MIDIEditor_OnCommand
#define REAPERAPI_WANT_MIDI_CountEvts
#define REAPERAPI_WANT_MIDI_GetNote
#define REAPERAPI_WANT_MIDI_GetPPQPosFromProjQN
#define REAPERAPI_WANT_MIDI_GetPPQPosFromProjTime
#define REAPERAPI_WANT_MIDI_InsertNote
#define REAPERAPI_WANT_MIDI_SelectAll
#define REAPERAPI_WANT_MIDI_SetNote
#define REAPERAPI_WANT_MIDI_Sort
#define REAPERAPI_WANT_Main_OnCommand
#define REAPERAPI_WANT_NamedCommandLookup
#define REAPERAPI_WANT_PlayTrackPreview2Ex
#define REAPERAPI_WANT_PreventUIRefresh
#define REAPERAPI_WANT_SectionFromUniqueID
#define REAPERAPI_WANT_SetEditCurPos2
#define REAPERAPI_WANT_SetExtState
#define REAPERAPI_WANT_SetMasterTrackVisibility
#define REAPERAPI_WANT_SetMediaTrackInfo_Value
#define REAPERAPI_WANT_SetTempoTimeSigMarker
#define REAPERAPI_WANT_SnapToGrid
#define REAPERAPI_WANT_StopTrackPreview2
#define REAPERAPI_WANT_TimeMap2_beatsToTime
#define REAPERAPI_WANT_TimeMap2_timeToBeats
#define REAPERAPI_WANT_TimeMap_GetTimeSigAtTime
#define REAPERAPI_WANT_TrackCtl_SetToolTip
#define REAPERAPI_WANT_TrackList_AdjustWindows
#define REAPERAPI_WANT_Undo_BeginBlock2
#define REAPERAPI_WANT_Undo_EndBlock2
#define REAPERAPI_WANT_Undo_OnStateChange_Item
#define REAPERAPI_WANT_UpdateTimeline
#define REAPERAPI_WANT_ValidatePtr2
#define REAPERAPI_WANT_get_config_var_string
#define REAPERAPI_WANT_kbd_translateAccelerator
#include <reaper_plugin_functions.h>

// posted to the main window
#define MSG_UPDATE (WM_USER + 0x10C1)
#define MSG_SPACE (WM_USER + 0x10C2)

// main.cpp: receive the messages of a window of REAPER before it does
void hook_window(HWND, WNDPROC);
bool is_hooked(HWND);
// let REAPER handle a message
LRESULT reaper_proc(HWND, UINT, WPARAM, LPARAM);
HWND find_child(HWND parent, int id, const char *class_name);
// Apply the scale of the interface and the one of the desktop, like REAPER does.
int scaled(double size);
// update everything soon, outside of the callbacks of REAPER
void post_update();
// changes when another project is opened, even in the same tab
bool same_project(char (&last)[4096]);

// Each of these is called after something may have changed.
void ruler_update(bool changed);
void loop_update();
void inspector_update(bool changed);
void piano_roll_update();
void add_button_update();

void ruler_stop();
void piano_roll_stop();

// space.cpp
void space_start();
void space_stop();
