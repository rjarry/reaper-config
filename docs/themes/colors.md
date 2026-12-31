# Theme colors, modes and fonts

[Index](../README.md)

Options > Themes and Layouts choose the look. Default: `Default_7.0.ReaperThemeZip`. Mine: **`Logic.ReaperThemeZip`**, made by `theme.py` from the default theme and `theme.ini`.

View > Theme development > Show theme tweak/configuration window. Colors are #rrggbb. A draw mode is an opacity, followed by the number of its blend mode when it is not the normal one. "Not set" is not in the theme file: REAPER uses its own value.

| Name | Default | Mine | Description |
|---|---|---|---|
| `col_main_bg` | #abb1b1 | **#2e2e2e** | Themed window background |
| `col_buttonbg` | #000000 |  | Button background |
| `col_seltrack` | #818989 | **#5a5a5a** | Selected track control panel background |
| `col_seltrack2` | #818989 |  | Unselected track control panel background |
| `pinned_track_gap` | #333333 |  | Arrange view color between pinned and unpinned tracks |
| `pinned_track_gap_mode` | 100% |  | Arrange view fill mode between pinned and unpinned tracks |
| `pinned_track_gap_unreachable` | #ff4040 |  | Arrange view color between pinned and unpinned tracks when some tracks are unreachable |
| `activetake_tag` | #0fff99 |  | Active media item take bar color |
| `selitem_tag` | #000000 |  | Selected media item bar color |
| `col_tr1_bg` | #424242 | **#2e2e2e** | Track background (odd tracks) |
| `col_tr2_bg` | #454545 | **#2e2e2e** | Track background (even tracks) |
| `selcol_tr1_bg` | #515151 | **#343434** | Selected track background (odd tracks) |
| `selcol_tr2_bg` | #4f4f4f | **#343434** | Selected track background (even tracks) |
| `region` | #508585 |  | Regions |
| `marker` | #a00000 | **#6a6a6a** | Markers |
| `region_edge_sel` | #d7ffff |  | Region text and edge (selected) |
| `marker_edge_sel` | #ffd5d5 |  | Marker text and edge (selected) |
| `col_mi_leftb` | not set |  | Media item left edge overlay blend mode |
| `col_mi_leftsel` | not set |  | Media item left edge overlay (selected) |
| `col_mi_leftselb` | not set |  | Media item left edge overlay blend mode (selected) |
| `ui_img` | `Default_7.0_unpacked` |  | Folder of the images of the theme |
| `col_cursor` | #339887 | **#ffffff** | Edit cursor |
| `col_tsigmark` | #0e1211 |  | Tempo/time signature markers |
| `col_main_bg2` | #333333 | **#2e2e2e** | Main window/transport background |
| `col_main_text2` | #8c8c8c | **#c8c8c8** | Main window/transport text |
| `col_main_textshadow` | #333333 |  | Main window text shadow (ignored if too close to text color) |
| `col_main_3dhl` | #333333 |  | Main window 3D highlight |
| `col_main_3dsh` | #333333 |  | Main window 3D shadow |
| `col_main_resize2` | #14a08c |  | Main window pane resize mouseover |
| `col_repos` | not set |  | Drag/drop preview indicator (dock, managers, etc) |
| `col_main_text` | #1e2222 | **#e0e0e0** | Themed window text |
| `col_main_editbk` | #dee0e0 | **#242424** | Themed window edit background |
| `col_transport_editbk` | #333333 | **#1c1c1c** | Transport edit background |
| `col_toolbar_text` | #9f9f9f | **#c8c8c8** | Toolbar button text |
| `col_toolbar_text_on` | #1abc98 | **#6fb1ff** | Toolbar button enabled text |
| `col_toolbar_frame` | #474e4e |  | Toolbar frame when floating or docked |
| `toolbararmed_color` | #14a08c |  | Toolbar button armed color |
| `toolbararmed_drawmode` | 100%, blend 254 |  | Toolbar button armed fill mode |
| `io_text` | #434747 |  | I/O window text |
| `io_3dhl` | #818787 |  | I/O window 3D highlight |
| `io_3dsh` | #cbcdcd |  | I/O window 3D shadow |
| `genlist_bg` | #dcdede |  | Window list background |
| `genlist_fg` | #242b2b |  | Window list text |
| `genlist_grid` | #afb6b6 |  | Window list grid lines |
| `genlist_selbg` | #466168 |  | Window list selected row |
| `genlist_selfg` | #ffffff |  | Window list selected text |
| `genlist_seliabg` | #f0f0f0 |  | Window list selected row (inactive) |
| `genlist_seliafg` | #000000 |  | Window list selected text (inactive) |
| `genlist_hilite` | #0000e0 |  | Window list highlighted text |
| `genlist_hilite_sel` | #c0c0ff |  | Window list highlighted selected text |
| `genlist_hilite_dark` | not set |  | Window list highlighted text, dark mode |
| `genlist_hilite_dark_sel` | not set |  | Window list highlighted selected text, dark mode |
| `col_tcp_text` | #121a1d | **#e6e6e6** | Track panel text |
| `col_tcp_textsel` | #121a1d | **#ffffff** | Track panel (selected) text |
| `tcplocked_color` | #333333 |  | Locked track control panel overlay color |
| `tcplocked_drawmode` | 75% |  | Locked track control panel fill mode |
| `col_tracklistbg` | #333333 | **#2e2e2e** | Empty track list area |
| `col_mixerbg` | #333333 | **#575757** | Empty mixer list area |
| `col_arrangebg` | #454545 | **#2e2e2e** | Empty arrange view area |
| `arrange_vgrid` | #464646 | **#363636** | Empty arrange view area vertical grid shading |
| `tcp_pinned_track_gap` | not set |  | Track panel color between pinned and unpinned tracks |
| `tcp_pinned_track_gap_unreachable` | not set |  | Track panel color between pinned and unpinned tracks when some tracks are unreachable |
| `tcp_pinned_track_gap_mode` | not set |  | Track panel fill mode between pinned and unpinned tracks |
| `lb_font` | Inter 11px |  | Volume/pan label font |
| `lb_font2` | Inter 13px |  | Track title font |
| `user_font0` | Inter Medium 9px weight 500 | **Inter Medium 11px weight 500** | WALTER font 1 |
| `user_font1` | Inter Medium 11px weight 500 |  | WALTER font 2 |
| `user_font2` | Inter Medium 11px weight 500 |  | WALTER font 3 |
| `user_font3` | Inter 12px |  | WALTER font 4 |
| `user_font4` | Inter 13px |  | WALTER font 5 |
| `user_font5` | Inter 13px |  | WALTER font 6 |
| `user_font6` | Inter 15px |  | WALTER font 7 |
| `user_font7` | Inter 16px |  | WALTER font 8 |
| `user_font8` | Inter 19px |  | WALTER font 9 |
| `user_font9` | Inter 20px |  | WALTER font 10 |
| `user_font10` | Inter 19px |  | WALTER font 11 |
| `user_font11` | Inter 20px |  | WALTER font 12 |
| `user_font12` | Inter 21px |  | WALTER font 13 |
| `user_font13` | Inter 24px |  | WALTER font 14 |
| `user_font14` | Inter 27px |  | WALTER font 15 |
| `user_font15` | Inter 29px |  | WALTER font 16 |
| `col_fadearm` | #c6113c |  | Fader background when automation recording |
| `col_fadearm2` | #006448 |  | Fader background when automation playing |
| `col_fadearm3` | #805000 |  | Fader background when in inactive touch/latch |
| `col_tl_fg` | #848484 | **#c8c8c8** | Timeline foreground |
| `col_tl_fg2` | #6f6f6f | **#6a6a6a** | Timeline foreground (secondary markings) |
| `col_tl_bg` | #333333 |  | Timeline background |
| `col_tl_bgsel` | #ffffff | **#c09930** | Time selection color |
| `timesel_drawmode` | 7% |  | Time selection fill mode |
| `col_tl_bgsel2` | #828888 | **#c09930** | Timeline background (in loop points) |
| `tl_font` | Inter Medium 12px weight 500 | **Inter Medium 13px weight 500** | Timeline font |
| `col_trans_bg` | #333333 | **#1c1f24** | Transport status background |
| `col_trans_fg` | #7c7c7c | **#c3dcf5** | Transport status text |
| `trans_font` | Calibri 13px |  | Transport status font |
| `playrate_edited` | #00ffac |  | Project play rate control when not 1.0 |
| `selitem_dot` | #ffffff |  | Media item selection indicator |
| `col_mi_label` | #2c2c2c | **#ffffff** | Media item label |
| `col_mi_label_sel` | #000000 | **#10243c** | Media item label (selected) |
| `col_mi_label_float` | #a7adad | **#e6e6e6** | Floating media item label |
| `col_mi_label_float_sel` | #dfdee0 | **#ffffff** | Floating media item label (selected) |
| `mi_font` | Inter Medium 11px weight 500 | **Inter Medium 13px weight 500** | Media item label font |
| `col_mi_bg2` | #818989 | **#2a5683** | Media item background (odd tracks) |
| `col_mi_bg` | #818989 | **#2a5683** | Media item background (even tracks) |
| `col_tr1_itembgsel` | #b1b4b4 | **#8fbcf2** | Media item background selected (odd tracks) |
| `col_tr2_itembgsel` | #b1b4b4 | **#8fbcf2** | Media item background selected (even tracks) |
| `itembg_drawmode` | 100% |  | Media item background fill mode |
| `col_tr1_peaks` | #1a1a1a | **#d3e6fb** | Media item peaks (odd tracks) |
| `col_tr2_peaks` | #191919 | **#d3e6fb** | Media item peaks (even tracks) |
| `col_tr1_ps2` | #535353 | **#16375f** | Media item peaks when selected (odd tracks) |
| `col_tr2_ps2` | #535353 | **#16375f** | Media item peaks when selected (even tracks) |
| `col_peaksedge` | #3b3b3b |  | Media item peaks edge highlight (odd tracks) |
| `col_peaksedge2` | #3b3b3b |  | Media item peaks edge highlight (even tracks) |
| `col_peaksedgesel` | #e1e1e1 |  | Media item peaks edge highlight when selected (odd tracks) |
| `col_peaksedgesel2` | #e1e1e1 |  | Media item peaks edge highlight when selected (even tracks) |
| `cc_chase_drawmode` | 25% |  | Media item MIDI CC peaks fill mode |
| `col_peaksfade` | #00518c |  | Media item peaks when active in crossfade editor (fade-out) |
| `col_peaksfade2` | #8c0071 |  | Media item peaks when active in crossfade editor (fade-in) |
| `col_mi_fades` | #790000 |  | Media item fade/volume controls |
| `fadezone_color` | #480000 |  | Media item fade quiet zone fill color |
| `fadezone_drawmode` | 15% |  | Media item fade quiet zone fill mode |
| `fadearea_color` | #000060 |  | Media item fade full area fill color |
| `fadearea_drawmode` | 0% |  | Media item fade full area fill mode |
| `lpffadecol` | not set |  | Media item LPF fade color |
| `lpffademode` | not set |  | Media item LPF fade fill mode |
| `col_mi_left` | not set |  | Media item left edge overlay |
| `col_mi_fade2` | #fffbfb |  | Media item edges of controls |
| `col_mi_fade2_drawmode` | 30% |  | Media item edges of controls blend mode |
| `item_grouphl` | #33b830 |  | Media item edge when selected via grouping |
| `col_offlinetext` | #304247 |  | Media item "offline" text |
| `col_stretchmarker` | #c5c5c5 |  | Media item stretch marker line |
| `col_stretchmarker_h0` | #c3c3c3 |  | Media item stretch marker handle (1x) |
| `col_stretchmarker_h1` | #0099ec |  | Media item stretch marker handle (>1x) |
| `col_stretchmarker_h2` | #df0000 |  | Media item stretch marker handle (&lt;1x) |
| `col_stretchmarker_b` | #ffffff |  | Media item stretch marker handle edge |
| `col_stretchmarkerm` | 66% |  | Media item stretch marker blend mode |
| `col_stretchmarker_text` | #d3d3d3 |  | Media item stretch marker text |
| `col_stretchmarker_tm` | #00ea00 |  | Media item transient guide handle |
| `take_marker` | #e6db13 |  | Media item take marker |
| `take_marker_sel` | #736d09 |  | Media item take marker when item selected |
| `track_lane_tabcol` | #576057 |  | Track fixed lane button |
| `track_lanesolo_tabcol` | #c9c926 |  | Track fixed lane button when only this lane plays |
| `track_lanesolo_text` | #c8c8c8 |  | Track fixed lane button text |
| `track_lane_gutter` | #808080 |  | Track fixed lane add area |
| `track_lane_gutter_drawmode` | 25% |  | Track fixed lane add fill mode |
| `col_tr1_divline` | #424242 | **#1d1d1d** | Track divider line (odd tracks) |
| `col_tr2_divline` | #454545 | **#1d1d1d** | Track divider line (even tracks) |
| `col_envlane1_divline` | #727878 |  | Envelope lane divider line (odd tracks) |
| `col_envlane2_divline` | #727878 |  | Envelope lane divider line (even tracks) |
| `mute_overlay_col` | #414141 |  | Muted/unsoloed track/item overlay color |
| `mute_overlay_mode` | 65% |  | Muted/unsoloed track/item overlay mode |
| `inactive_take_overlay_col` | #303030 |  | Inactive take/lane overlay color |
| `inactive_take_overlay_mode` | 50% |  | Inactive take/lane overlay mode |
| `locked_overlay_col` | #000000 |  | Locked track/item overlay color |
| `locked_overlay_mode` | 36%, blend 3 |  | Locked track/item overlay mode |
| `marquee_fill` | #80806e |  | Marquee fill |
| `marquee_drawmode` | 60%, blend 3 |  | Marquee fill mode |
| `marquee_outline` | #ffffff |  | Marquee outline |
| `marqueezoom_fill` | #ffffff |  | Marquee zoom fill |
| `marqueezoom_drawmode` | 25%, blend 2 |  | Marquee zoom fill mode |
| `marqueezoom_outline` | #00ff00 |  | Marquee zoom outline |
| `areasel_fill` | #1fe9c0 |  | Razor edit area fill |
| `areasel_drawmode` | 9%, blend 1 |  | Razor edit area fill mode |
| `areasel_outline` | #00fbc9 |  | Razor edit area outline |
| `areasel_outlinemode` | 75% |  | Razor edit area outline mode |
| `linkedlane_fill` | #ffcb00 |  | Fixed lane comp area fill |
| `linkedlane_fillmode` | 5%, blend 1 |  | Fixed lane comp area fill mode |
| `linkedlane_outline` | #ffeda4 |  | Fixed lane comp area outline |
| `linkedlane_outlinemode` | 75% |  | Fixed lane comp area outline mode |
| `linkedlane_unsynced` | #00c6ff |  | Fixed lane comp lane unsynced media item |
| `linkedlane_unsynced_mode` | 100% |  | Fixed lane comp lane unsynced media item mode |
| `col_cursor2` | #339887 | **#ffffff** | Edit cursor (alternate) |
| `playcursor_color` | #efc852 | **#ffffff** | Play cursor |
| `playcursor_drawmode` | 50% |  | Play cursor mode |
| `col_gridlines2` | #000000 | **#424242** | Grid lines (start of measure) |
| `col_gridlines2dm` | 75% | **100%** | Grid lines (start of measure) - draw mode |
| `col_gridlines3` | #000000 | **#393939** | Grid lines (start of beats) |
| `col_gridlines3dm` | 33% | **100%** | Grid lines (start of beats) - draw mode |
| `col_gridlines` | #000000 | **#343434** | Grid lines (in between beats) |
| `col_gridlines1dm` | 35% | **100%** | Grid lines (in between beats) - draw mode |
| `guideline_color` | #009d99 |  | Editing guide line |
| `guideline_drawmode` | 75% |  | Editing guide mode |
| `mouseitem_color` | #c4ffc4 |  | Mouse position indicator |
| `mouseitem_mode` | 50% |  | Mouse position indicator mode |
| `region_lane_bg` | #333333 | **#2a2a2a** | Ruler lane background |
| `marker_lane_bg` | #3c3c3c | **#2a2a2a** | Ruler lane divider line |
| `ruler_header_text` | not set |  | Ruler lane header text |
| `region_lane_text` | #c5ebeb |  | Region text |
| `region_edge` | #68a4a4 |  | Region edge |
| `marker_lane_text` | #cfa0a0 |  | Marker text |
| `marker_edge` | #d20000 | **#6a6a6a** | Marker edge |
| `ts_lane_bg` | #3c3c3c | **#2a2a2a** | Tempo/time signature lane background |
| `ts_lane_text` | #a5a5a5 |  | Tempo/time signature lane text |
| `timesig_sel_bg` | #a00000 |  | Tempo/time signature marker selected background |
| `col_routinghl1` | #ffffc0 |  | Routing matrix row highlight |
| `col_routinghl2` | #8080ff |  | Routing matrix column highlight |
| `col_routingact` | #40ff40 |  | Routing matrix input activity highlight |
| `col_vudoint` | off |  | Theme has interlaced VU meters |
| `col_vuclip` | #bb2500 | **#ff3b30** | VU meter clip indicator |
| `col_vudbscale` | not set |  | VU meters dB scales (not record armed) |
| `col_vudbscale2` | not set |  | VU meters dB scales (record armed) |
| `col_vutop` | #00fe95 | **#f0a030** | VU meter top |
| `col_vumid` | #00daad | **#c9d63c** | VU meter middle |
| `col_vubot` | #00bfbf | **#4ddc62** | VU meter bottom |
| `col_vuintcol` | #202020 |  | VU meter interlace/edge color |
| `vu_gr_bgcol` | #202020 |  | VU meter gain reduction background |
| `vu_gr_fgcol` | #e0e000 |  | VU meter gain reduction indicator |
| `col_vumidi` | #ffc400 |  | VU meter midi activity |
| `col_vuind1` | #202020 |  | VU (indicator) - no signal |
| `col_vuind2` | #002800 |  | VU (indicator) - low signal |
| `col_vuind3` | #20ff00 |  | VU (indicator) - med signal |
| `col_vuind4` | #ffff00 |  | VU (indicator) - hot signal |
| `mcp_sends_normal` | #bfbfbf | **#ffffff** | Sends text: normal |
| `mcp_sends_muted` | #d83d3d |  | Sends text: muted |
| `mcp_send_midihw` | #69f1d6 |  | Sends text: MIDI hardware |
| `mcp_sends_levels` | #304247 |  | Sends level |
| `send_meter_tint_mode` | not set |  | Send custom color tint - draw mode |
| `mcp_fx_normal` | #262626 | **#ffffff** | FX insert text: normal |
| `mcp_fx_bypassed` | #dfbe00 | **#a0a0a0** | FX insert text: bypassed |
| `mcp_fx_offlined` | #ff155b |  | FX insert text: offline |
| `mcp_fxparm_normal` | #262626 |  | FX parameter text: normal |
| `mcp_fxparm_bypassed` | #d37841 |  | FX parameter text: bypassed |
| `mcp_fxparm_offlined` | #d83d3d |  | FX parameter text: offline |
| `tcp_list_scrollbar` | #000000 |  | List scrollbar (track panel) |
| `tcp_list_scrollbar_mode` | 20% |  | List scrollbar (track panel) - draw mode |
| `tcp_list_scrollbar_mouseover` | #14614e |  | List scrollbar mouseover (track panel) |
| `mcp_list_scrollbar` | #ffffff |  | List scrollbar (mixer panel) |
| `tcp_list_scrollbar_mouseover_mode` | 80% |  | List scrollbar mouseover (track panel) - draw mode |
| `mcp_list_scrollbar_mode` | 12% |  | List scrollbar (mixer panel) - draw mode |
| `mcp_list_scrollbar_mouseover` | #40bf9f |  | List scrollbar mouseover (mixer panel) |
| `midi_rulerbg` | #444444 | **#333333** | MIDI editor ruler background |
| `midi_rulerfg` | #9a9a9a | **#c8c8c8** | MIDI editor ruler text |
| `mcp_list_scrollbar_mouseover_mode` | 50% |  | List scrollbar mouseover (mixer panel) - draw mode |
| `midi_grid2` | #ffffff | **#484848** | MIDI editor grid line (start of measure) |
| `midi_griddm2` | 12% | **100%** | MIDI editor grid line (start of measure) - draw mode |
| `midi_grid3` | #000000 | **#3c3c3c** | MIDI editor grid line (start of beats) |
| `midi_griddm3` | 20% | **100%** | MIDI editor grid line (start of beats) - draw mode |
| `midi_grid1` | #000000 | **#343434** | MIDI editor grid line (between beats) |
| `midi_griddm1` | 12% | **100%** | MIDI editor grid line (between beats) - draw mode |
| `midi_trackbg1` | #464646 | **#2d2d2d** | MIDI editor background color (naturals) |
| `midi_trackbg2` | #3e3e3e | **#232323** | MIDI editor background color (sharps/flats) |
| `midi_trackbg_outer1` | #333333 | **#262626** | MIDI editor background color, out of bounds (naturals) |
| `midi_trackbg_outer2` | #363636 | **#1d1d1d** | MIDI editor background color, out of bounds (sharps/flats) |
| `midi_selpitch1` | #42645e | **#2d2d2d** | MIDI editor background color, selected pitch (naturals) |
| `midi_selpitch2` | #476963 | **#232323** | MIDI editor background color, selected pitch (sharps/flats) |
| `midi_selbg` | #ffffff |  | MIDI editor time selection color |
| `midi_selbg_drawmode` | 6%, blend 1 |  | MIDI editor time selection fill mode |
| `midi_gridhc` | #000000 |  | MIDI editor CC horizontal center line |
| `midi_gridhcdm` | 100% |  | MIDI editor CC horizontal center line - draw mode |
| `midi_gridh` | #000000 |  | MIDI editor CC horizontal line |
| `midi_gridhdm` | 50% |  | MIDI editor CC horizontal line - draw mode |
| `midi_ccbut` | #6f6f6f |  | MIDI editor CC lane add/remove buttons |
| `midi_ccbut_text` | #4d4d4d |  | MIDI editor CC lane button text |
| `midi_ccbut_arrow` | #4d4d4d |  | MIDI editor CC lane button arrow |
| `midioct` | #2e2e2e |  | MIDI editor octave line color |
| `midi_inline_trackbg1` | #464646 |  | MIDI inline background color (naturals) |
| `midi_inline_trackbg2` | #3e3e3e |  | MIDI inline background color (sharps/flats) |
| `midioct_inline` | #2e2e2e |  | MIDI inline octave line color |
| `midi_endpt` | #13bd99 |  | MIDI editor end marker |
| `midi_notebg` | #000000 |  | MIDI editor note, unselected (midi_note_colormap overrides) |
| `midi_notefg` | #ffffff |  | MIDI editor note, selected (midi_note_colormap overrides) |
| `midi_notemute` | #800000 |  | MIDI editor note, muted, unselected (midi_note_colormap overrides) |
| `midi_notemute_sel` | #ff0000 |  | MIDI editor note, muted, selected (midi_note_colormap overrides) |
| `midi_itemctl` | #000000 |  | MIDI editor note controls |
| `midi_ofsn` | #494949 |  | MIDI editor note (offscreen) |
| `midi_ofsnsel` | #13bd99 |  | MIDI editor note (offscreen, selected) |
| `midi_editcurs` | #339887 | **#ffffff** | MIDI editor cursor |
| `midi_pkey1` | #ffffff |  | MIDI piano key color (naturals background, sharps/flats text) |
| `midi_pkey2` | #000000 |  | MIDI piano key color (sharps/flats background, naturals text) |
| `midi_pkey3` | #5d5d5d |  | MIDI piano key color (selected) |
| `midi_noteon_flash` | #400000 |  | MIDI piano key note-on flash |
| `midi_leftbg` | #abb1b1 | **#383838** | MIDI piano pane background |
| `midifont_col_light_unsel` | #ffffff |  | MIDI editor note text and control color, unselected (light) |
| `midifont_col_dark_unsel` | #000000 |  | MIDI editor note text and control color, unselected (dark) |
| `midifont_mode_unsel` | 50% | **75%** | MIDI editor note text and control mode, unselected |
| `midifont_col_light` | #ffffff |  | MIDI editor note text and control color (light) |
| `midifont_col_dark` | #000000 |  | MIDI editor note text and control color (dark) |
| `midifont_mode` | 75% | **100%** | MIDI editor note text and control mode |
| `score_bg` | #ffffff |  | MIDI notation editor background |
| `score_fg` | #000000 |  | MIDI notation editor staff/notation/text |
| `score_sel` | #0000ff |  | MIDI notation editor selected staff/notation/text |
| `score_timesel` | #ffffe0 |  | MIDI notation editor time selection |
| `score_loop` | #ffc000 |  | MIDI notation editor loop points, selected pitch |
| `midieditorlist_bg` | #545454 |  | MIDI list editor background |
| `midieditorlist_fg` | #e0e0e0 |  | MIDI list editor text |
| `midieditorlist_grid` | #abb1b1 |  | MIDI list editor grid lines |
| `midieditorlist_selbg` | #eef0f0 |  | MIDI list editor selected row |
| `midieditorlist_selfg` | #2a2c2c |  | MIDI list editor selected text |
| `midieditorlist_seliabg` | #f0f0f0 |  | MIDI list editor selected row (inactive) |
| `midieditorlist_seliafg` | #000000 |  | MIDI list editor selected text (inactive) |
| `midieditorlist_bg2` | #aab0b0 |  | MIDI list editor background (secondary) |
| `midieditorlist_fg2` | #444646 |  | MIDI list editor text (secondary) |
| `midieditorlist_selbg2` | #d6d9d9 |  | MIDI list editor selected row (secondary) |
| `midieditorlist_selfg2` | #4b4d4d |  | MIDI list editor selected text (secondary) |
| `col_explorer_sel` | #ffffff |  | Media explorer selection |
| `col_explorer_seldm` | 40% |  | Media explorer selection mode |
| `col_explorer_seledge` | #000000 |  | Media explorer selection edge |
| `explorer_grid` | #ffffff |  | Media explorer grid, markers |
| `explorer_pitchtext` | #ffffff |  | Media explorer pitch detection text |
| `col_explorer_playtext` | not set |  | Media explorer playing item text |
| `col_explorer_playtext_dark` | not set |  | Media explorer playing item text, dark mode |
| `docker_shadow` | #333333 | **#262626** | Tab control shadow |
| `docker_selface` | #7d8989 | **#4a4a4a** | Tab control selected tab |
| `docker_unselface` | #2a2a2a | **#2e2e2e** | Tab control unselected tab |
| `docker_text` | #818989 | **#a0a0a0** | Tab control text |
| `docker_text_sel` | #1a1a1a | **#ffffff** | Tab control text selected tab |
| `docker_bg` | #3c3c3c | **#262626** | Tab control background |
| `windowtab_bg` | #3c3c3c | **#262626** | Tab control background in windows |
| `auto_item_unsel` | #606060 |  | Envelope: Unselected automation item |
| `col_env1` | #2bff35 |  | Envelope: Volume (pre-FX) |
| `col_env2` | #40ffb3 |  | Envelope: Volume |
| `env_trim_vol` | #ff0495 |  | Envelope: Trim Volume |
| `col_env3` | #ff0000 |  | Envelope: Pan (pre-FX) |
| `col_env4` | #ffaa2b |  | Envelope: Pan |
| `env_track_mute` | #ff355e |  | Envelope: Mute |
| `col_env5` | #c1ffe1 |  | Envelope: Master playrate |
| `col_env6` | #00ffff |  | Envelope: Master tempo |
| `col_env7` | #ffff00 |  | Envelope: Width / Send volume |
| `col_env8` | #acff2f |  | Envelope: Send pan |
| `col_env9` | #fffc91 |  | Envelope: Send volume 2 |
| `col_env10` | #ddff9d |  | Envelope: Send pan 2 |
| `env_sends_mute` | #f43100 |  | Envelope: Send mute |
| `col_env11` | #00ffff |  | Envelope: Audio hardware output volume |
| `col_env12` | #ffff00 |  | Envelope: Audio hardware output pan |
| `col_env13` | #b56aff |  | Envelope: FX parameter 1 |
| `col_env14` | #4ab3ff |  | Envelope: FX parameter 2 |
| `col_env15` | #4a5cff |  | Envelope: FX parameter 3 |
| `col_env16` | #00f2ff |  | Envelope: FX parameter 4 |
| `env_item_vol` | #ff2f6d |  | Envelope: Item take volume |
| `env_item_pan` | #ffbd64 |  | Envelope: Item take pan |
| `env_item_mute` | #ff6faf |  | Envelope: Item take mute |
| `env_item_pitch` | #00ffff |  | Envelope: Item take pitch |
| `env_item_sampleedit` | not set |  | Envelope: Item take sample edit |
| `wiring_grid2` | #2e2e2e |  | Wiring: Background |
| `wiring_grid` | #333333 |  | Wiring: Background grid lines |
| `wiring_border` | #999999 |  | Wiring: Box border |
| `wiring_tbg` | #262626 |  | Wiring: Box background |
| `wiring_ticon` | #cccccc |  | Wiring: Box foreground |
| `wiring_recbg` | #654d4d |  | Wiring: Record section background |
| `wiring_recitem` | #3f2121 |  | Wiring: Record section foreground |
| `wiring_media` | #204020 |  | Wiring: Media |
| `wiring_recv` | #5c5c5c |  | Wiring: Receives |
| `wiring_send` | #5c5c5c |  | Wiring: Sends |
| `wiring_fader` | #8080c0 |  | Wiring: Fader |
| `wiring_parent` | #408080 |  | Wiring: Master/Parent |
| `wiring_parentwire_border` | #646464 |  | Wiring: Master/Parent wire border |
| `wiring_parentwire_master` | #c0c0c0 |  | Wiring: Master/Parent to master wire |
| `wiring_parentwire_folder` | #808080 |  | Wiring: Master/Parent to parent folder wire |
| `wiring_pin_normal` | #c0c0c0 |  | Wiring: Pins normal |
| `wiring_pin_connected` | #609060 |  | Wiring: Pins connected |
| `wiring_pin_disconnected` | #402020 |  | Wiring: Pins disconnected |
| `wiring_horz_col` | #484848 |  | Wiring: Horizontal pin connections |
| `wiring_sendwire` | #808080 |  | Wiring: Send hanging wire |
| `wiring_hwoutwire` | #808080 |  | Wiring: Hardware output wire |
| `wiring_recinputwire` | #ff8080 |  | Wiring: Record input wire |
| `wiring_hwout` | #404040 |  | Wiring: System hardware outputs |
| `wiring_recinput` | #804040 |  | Wiring: System record inputs |
| `wiring_activity` | #40ff40 |  | Wiring: Activity lights |
| `autogroup` | #ffffff |  | Automatic track group |
| `group_0` | #ff0000 |  | Group #1 |
| `group_1` | #00ff00 |  | Group #2 |
| `group_2` | #0000ff |  | Group #3 |
| `group_3` | #ffff00 |  | Group #4 |
| `group_4` | #ff00ff |  | Group #5 |
| `group_5` | #00ffff |  | Group #6 |
| `group_6` | #c00000 |  | Group #7 |
| `group_7` | #00c000 |  | Group #8 |
| `group_8` | #0000c0 |  | Group #9 |
| `group_9` | #c0c000 |  | Group #10 |
| `group_10` | #c000c0 |  | Group #11 |
| `group_11` | #00c0c0 |  | Group #12 |
| `group_12` | #800000 |  | Group #13 |
| `group_13` | #008000 |  | Group #14 |
| `group_14` | #000080 |  | Group #15 |
| `group_15` | #808000 |  | Group #16 |
| `group_16` | #800080 |  | Group #17 |
| `group_17` | #008080 |  | Group #18 |
| `group_18` | #c08000 |  | Group #19 |
| `group_19` | #00c080 |  | Group #20 |
| `group_20` | #0080c0 |  | Group #21 |
| `group_21` | #c08000 |  | Group #22 |
| `group_22` | #8000c0 |  | Group #23 |
| `group_23` | #80c000 |  | Group #24 |
| `group_24` | #400000 |  | Group #25 |
| `group_25` | #004000 |  | Group #26 |
| `group_26` | #000040 |  | Group #27 |
| `group_27` | #404000 |  | Group #28 |
| `group_28` | #400040 |  | Group #29 |
| `group_29` | #004040 |  | Group #30 |
| `group_30` | #400040 |  | Group #31 |
| `group_31` | #004040 |  | Group #32 |
| `group_32` | #80ffff |  | Group #33 |
| `group_33` | #800080 |  | Group #34 |
| `group_34` | #01ff80 |  | Group #35 |
| `group_35` | #8000ff |  | Group #36 |
| `group_36` | #01ffff |  | Group #37 |
| `group_37` | #010080 |  | Group #38 |
| `group_38` | #80ffe0 |  | Group #39 |
| `group_39` | #803f80 |  | Group #40 |
| `group_40` | #20ff80 |  | Group #41 |
| `group_41` | #803fe0 |  | Group #42 |
| `group_42` | #20ffe0 |  | Group #43 |
| `group_43` | #203f80 |  | Group #44 |
| `group_44` | #80ffc0 |  | Group #45 |
| `group_45` | #807f80 |  | Group #46 |
| `group_46` | #40ff80 |  | Group #47 |
| `group_47` | #807fc0 |  | Group #48 |
| `group_48` | #40ffc0 |  | Group #49 |
| `group_49` | #407f80 |  | Group #50 |
| `group_50` | #807fe0 |  | Group #51 |
| `group_51` | #403f80 |  | Group #52 |
| `group_52` | #207f80 |  | Group #53 |
| `group_53` | #807fe0 |  | Group #54 |
| `group_54` | #20ffc0 |  | Group #55 |
| `group_55` | #803fc0 |  | Group #56 |
| `group_56` | #80ffa0 |  | Group #57 |
| `group_57` | #80bf80 |  | Group #58 |
| `group_58` | #60ff80 |  | Group #59 |
| `group_59` | #80bfa0 |  | Group #60 |
| `group_60` | #60ffa0 |  | Group #61 |
| `group_61` | #60bf80 |  | Group #62 |
| `group_62` | #60ffa0 |  | Group #63 |
| `group_63` | #60bf80 |  | Group #64 |
| `col_nodarkmodemiscwnd` | on |  | Do not use window theming on dark mode |
