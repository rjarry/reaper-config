# Windows, menus and dialogs

[Index](../README.md)

- [Colors of windows, menus and dialogs](#colors-of-windows-menus-and-dialogs)
- [Window system settings](#window-system-settings)

## Colors of windows, menus and dialogs

On Linux, menus and dialogs are drawn by the SWELL library, with the colors of `libSwell.colortheme` or my `libSwell-user.colortheme`. They do not depend on the theme.

The first file is in the installation folder of REAPER. The second one is in its configuration folder, copied there by `make install` from `config/`, and its values take priority. Restart REAPER after a change.

| Name | Default | Mine | Description |
|---|---|---|---|
| `default_font_face` | Liberation Sans |  | Font of dialogs and menus |
| `default_font_size` | 13 |  | Text of dialogs, drop-down menus and right-click menus, which have no size of their own |
| `menubar_height` | 17 |  | Height of the menu bar |
| `menubar_font_size` | 12 |  | Text of the menu bar only (File, Edit...). Raise `menubar_height` with it. |
| `menubar_spacing_width` | 8 |  | Menubar spacing width |
| `menubar_margin_width` | 6 |  | Menubar margin width |
| `scrollbar_width` | 14 |  | Scrollbar width |
| `scrollbar_min_thumb_height` | 4 |  | Scrollbar min thumb height |
| `combo_height` | 20 |  | Combo height |
| `_3dface` | #B3B3B3 | **#383838** | Face of windows |
| `_3dshadow` | #BFBFBF | **#242424** | Dark edge of 3d elements |
| `_3dhilight` | #A8A8A8 | **#4c4c4c** | Lit edge of 3d elements |
| `_3ddkshadow` | #303030 | **#1a1a1a** | Darkest edge of 3d elements |
| `button_bg` | same as `_3dface` | **#4a4a4a** | Button background |
| `button_text` | #262626 | **#e0e0e0** | Button text |
| `button_text_disabled` | #808080 |  | Button text disabled |
| `button_shadow` | #808080 | **#2a2a2a** | Button shadow |
| `button_hilight` | #BFBFBF | **#5c5c5c** | Button lit edge |
| `checkbox_text` | #262626 | **#e0e0e0** | Checkbox text |
| `checkbox_text_disabled` | #808080 |  | Checkbox text disabled |
| `checkbox_fg` | #262626 | **#e0e0e0** | Checkbox foreground |
| `checkbox_inter` | #BFBFBF | **#707070** | Checkbox undefined state |
| `checkbox_bg` | #E6E6E6 | **#242424** | Checkbox background |
| `scrollbar` | #202020 | **#808080** | Scrollbar |
| `scrollbar_fg` | #a0a0a0 | **#6a6a6a** | Scrollbar foreground |
| `scrollbar_bg` | #e0e0e0 | **#2a2a2a** | Scrollbar background |
| `edit_cursor` | #0080ff | **#6fb1ff** | Text field cursor |
| `edit_bg` | #E6E6E6 | **#242424** | Text field background |
| `edit_bg_disabled` | #B3B3B3 | **#333333** | Text field background disabled |
| `edit_text` | #262626 | **#e0e0e0** | Text field text |
| `edit_text_disabled` | #808080 |  | Text field text disabled |
| `edit_bg_sel` | #80c0ff | **#2f65a8** | Text field background when selected |
| `edit_text_sel` | #ffffff |  | Text field text when selected |
| `edit_hilight` | same as `_3dhilight` |  | Text field lit edge |
| `edit_shadow` | same as `_3dshadow` |  | Text field shadow |
| `info_bk` | #A3ACAC | **#4a4a4a** | Tooltip background |
| `info_text` | #2F3333 | **#e0e0e0** | Tooltip text |
| `menu_bg` | same as `_3dface` | **#383838** | Menu background |
| `menu_shadow` | same as `_3dshadow` |  | Menu shadow |
| `menu_hilight` | same as `_3dhilight` |  | Menu lit edge |
| `menu_text` | same as `button_text` | **#e0e0e0** | Menu text |
| `menu_text_disabled` | #808080 |  | Menu text disabled |
| `menu_bg_sel` | same as `menu_text` | **#2f65a8** | Menu background when selected |
| `menu_text_sel` | same as `menu_bg` | **#ffffff** | Menu text when selected |
| `menu_scroll` | #404040 | **#a0a0a0** | Menu scroll |
| `menu_scroll_arrow` | same as `_3dshadow` |  | Menu scroll arrow |
| `menu_submenu_arrow` | #575757 | **#a0a0a0** | Menu submenu arrow |
| `menubar_bg` | same as `menu_bg` |  | Menubar background |
| `menubar_text` | same as `menu_text` |  | Menubar text |
| `menubar_text_disabled` | #808080 | **#a0a0a0** | Menubar text disabled |
| `menubar_bg_sel` | same as `menu_bg_sel` |  | Menubar background when selected |
| `menubar_text_sel` | same as `menu_text_sel` |  | Menubar text when selected |
| `trackbar_track` | #e0e0e0 | **#242424** | Trackbar track |
| `trackbar_mark` | #606060 | **#808080** | Trackbar mark |
| `trackbar_knob` | #303030 | **#a0a0a0** | Trackbar knob |
| `progress` | #0080ff | **#3d85d8** | Progress |
| `label_text` | same as `button_text` | **#e0e0e0** | Label text |
| `label_text_disabled` | same as `button_text_disabled` |  | Label text disabled |
| `combo_text` | same as `button_text` | **#e0e0e0** | Combo text |
| `combo_text_disabled` | same as `button_text_disabled` |  | Combo text disabled |
| `combo_bg` | #BFBFBF | **#4a4a4a** | Combo background |
| `combo_bg2` | #BFBFBF | **#242424** | Combo second background |
| `combo_shadow` | #808080 | **#2a2a2a** | Combo shadow |
| `combo_hilight` | same as `_3dhilight` |  | Combo lit edge |
| `combo_arrow` | #404040 | **#c0c0c0** | Combo arrow |
| `combo_arrow_press` | same as `_3dhilight` |  | Combo arrow press |
| `listview_bg` | #CCCCCC | **#242424** | Listview background |
| `listview_bg_sel` | #466168 | **#2f65a8** | Listview background when selected |
| `listview_text` | #404040 | **#d8d8d8** | Listview text |
| `listview_text_sel` | #E6E6E6 | **#ffffff** | Listview text when selected |
| `listview_bg_sel_inactive` | #E6E6E6 |  | Listview background when selected inactive |
| `listview_text_sel_inactive` | #1A1A1A |  | Listview text when selected inactive |
| `listview_grid` | same as `_3dhilight` | **#333333** | Listview grid |
| `listview_hdr_arrow` | #606060 | **#c0c0c0** | Listview header arrow |
| `listview_hdr_shadow` | same as `_3dshadow` | **#242424** | Listview header shadow |
| `listview_hdr_hilight` | same as `_3dhilight` | **#4c4c4c** | Listview header lit edge |
| `listview_hdr_bg` | same as `_3dface` | **#383838** | Listview header background |
| `listview_hdr_text` | same as `button_text` | **#e0e0e0** | Listview header text |
| `treeview_text` | #404040 | **#d8d8d8** | Treeview text |
| `treeview_bg` | #CCCCCC | **#242424** | Treeview background |
| `treeview_bg_sel` | #466168 | **#2f65a8** | Treeview background when selected |
| `treeview_text_sel` | #E6E6E6 | **#ffffff** | Treeview text when selected |
| `treeview_bg_sel_inactive` | #E6E6E6 |  | Treeview background when selected inactive |
| `treeview_text_sel_inactive` | #1A1A1A |  | Treeview text when selected inactive |
| `treeview_arrow` | #404040 | **#a0a0a0** | Treeview arrow |
| `tab_shadow` | #BFBFBF | **#242424** | Tab shadow |
| `tab_hilight` | #808080 | **#5c5c5c** | Tab lit edge |
| `tab_text` | #262626 | **#e0e0e0** | Tab text |
| `focusrect` | #ffffff | **#6fb1ff** | Focusrect |
| `group_text` | #262626 | **#e0e0e0** | Group text |
| `group_shadow` | same as `_3dshadow` | **#242424** | Group shadow |
| `group_hilight` | same as `_3dhilight` | **#4c4c4c** | Group lit edge |
| `focus_hilight` | #E6E6E6 | **#3d85d8** | Focus lit edge |

## Window system settings

Section `[.swell]` of `reaper.ini`, only for Linux and without a window to change them. Mine are all at their default.

| Key | Default | Mine | Description |
|---|---|---|---|
| `gdk_borderless_window_mode` | auto (1) |  | How windows without borders are made. 0: normal hint, 1: dialog hint, 2: override redirect. |
| `gdk_fullscreen_dynamic` | auto (1 on kwin, otherwise 0) |  | Way of switching to full screen. The exact effect is not documented. |
| `gdk_fullscreen_for_owner_windows` | auto (1 on kwin, otherwise 0) |  | Way of showing the windows of a full screen window. The exact effect is not documented. |
| `gdk_instant_menubar_inactivation` | auto (1 on Wayland, otherwise 0) |  | The menu bar loses the focus immediately. |
| `gdk_owned_windows_in_tasklist` | auto (0) |  | Shows secondary windows in the task list of the desktop. |
| `gdk_owned_windows_keep_above` | auto (1) |  | Keeps secondary windows above the main one. |
| `max_open_files` | auto (the limit of the system, at most 16384) |  | Maximum number of open files. |
| `missing_glyph_fontlist` | (empty) |  | Fonts used for characters that the normal font does not have, separated by semicolons. |
| `ui_scale` | 1.0 |  | Scale of the sizes of `libSwell.colortheme`: menus and dialogs. |
| `ui_scale_auto` | 1 |  | 0: ignores the scale of the desktop. Only used when `ui_scale` is 1.0. |
