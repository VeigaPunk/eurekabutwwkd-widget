"""Command line for the tray module and the note window."""

from __future__ import annotations

import sys

HELP = """eurekabutwwkd — local post-it notes

  eurekabutwwkd capture    open a note and paste
  eurekabutwwkd list       list saved notes
  eurekabutwwkd waybar     print waybar JSON
  eurekabutwwkd add TEXT   save TEXT without opening a window

Notes stay in $XDG_DATA_HOME/eurekabutwwkd/notes.json. Nothing is sent anywhere.
"""


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "capture"
    if cmd in ("-h", "--help", "help"):
        print(HELP, end="")
        return 0
    if cmd == "waybar":
        from eurekabutwwkd.waybar import render

        print(render(), flush=True)
        return 0
    if cmd == "add":
        from eurekabutwwkd.notes import add_note
        from eurekabutwwkd.ui import ping_waybar

        body = " ".join(args[1:]) if len(args) > 1 else sys.stdin.read()
        try:
            note = add_note(body)
        except ValueError:
            print("Write something first", file=sys.stderr)
            return 1
        ping_waybar()
        print(note["id"])
        return 0
    if cmd in ("capture", "list"):
        from eurekabutwwkd.ui import run

        return run(cmd)
    print(HELP, end="", file=sys.stderr)
    return 2
