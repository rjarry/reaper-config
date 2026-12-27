#!/usr/bin/env python3
"""
Send the space bar to the main window of REAPER when a plugin window is focused.

The interface of a plugin is an X11 window from another client. It gets all keys
and REAPER never sees them. Started by __startup.lua, stops with REAPER.
"""

import re
import select

from Xlib import XK, X, display, error
from Xlib.protocol import event

RESOURCE_MASK = 0x1FFFFF  # the other bits of a window id tell its client
LOCKS = (0, X.LockMask, X.Mod2Mask, X.LockMask | X.Mod2Mask)


def is_foreign(window, client: int, depth: int = 4) -> bool:
    """
    Tell if a window or one of its descendants belongs to another client.
    """
    if window.id & ~RESOURCE_MASK != client:
        return True
    children = window.query_tree().children if depth else []
    return any(is_foreign(child, client, depth - 1) for child in children)


def reaper_windows(root) -> tuple:
    """
    Return the main window and the ones with a plugin interface.
    """
    main, plugins = None, []
    for window in root.query_tree().children:
        try:
            if "REAPER" not in (window.get_wm_class() or ()):
                continue
            if re.search(r"REAPER v\d.* - ", str(window.get_wm_name())):
                main = window
            elif is_foreign(window, window.id & ~RESOURCE_MASK):
                plugins.append(window)
        except error.BadWindow:
            pass  # closed in the meantime
    return main, plugins


def main():
    dpy = display.Display()
    dpy.set_error_handler(lambda *_: None)  # windows can close at any time
    root = dpy.screen().root
    space = dpy.keysym_to_keycode(XK.XK_space)
    grabbed: set[int] = set()
    started = False
    while True:
        window, plugins = reaper_windows(root)
        if window is None and started:
            return
        started = started or window is not None
        for plugin in plugins:
            if plugin.id not in grabbed:
                for lock in LOCKS:
                    plugin.grab_key(
                        space, lock, False, X.GrabModeAsync, X.GrabModeAsync
                    )
        grabbed = {plugin.id for plugin in plugins}
        dpy.flush()
        select.select([dpy], [], [], 0.5)
        while dpy.pending_events():
            e = dpy.next_event()
            if window and e.type in (X.KeyPress, X.KeyRelease):
                kind = event.KeyPress if e.type == X.KeyPress else event.KeyRelease
                window.send_event(
                    kind(
                        window=window,
                        root=root,
                        child=X.NONE,
                        time=e.time,
                        detail=e.detail,
                        state=0,
                        root_x=0,
                        root_y=0,
                        event_x=0,
                        event_y=0,
                        same_screen=1,
                    )
                )
        dpy.flush()


if __name__ == "__main__":
    main()
