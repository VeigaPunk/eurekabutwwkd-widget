# eurekabutwwkd

The third implementation of the gkeep post-it widget, and the recipient of the `eureka` reboot runs. After each queued eureka idea runs in OMP, eureka exports that session to HTML with `omp --export` and saves the export's `file://` link here as a new note. Once that note is on disk, eureka deletes the idea it came from. If the export or the save fails, eureka keeps the idea.

Apart from that, this is gkeep with one change: the chip, the icon and the card are International Klein Blue, `#002FA7`, with light ink on the card so the text stays readable. Click the tray chip, paste a note, save it. **All notes** lists every note as `dd:mm [hh:mm]` plus a short summary. The open note shows that same stamp at the top right.

Notes are a JSON file in `$XDG_DATA_HOME/eurekabutwwkd/` (usually `~/.local/share/eurekabutwwkd/notes.json`). That directory is outside this repo. Do not commit it. The program does not sign in and does not call Google or any other network service.

The card has the shape of an old Keep post-it.

The note face is **JetBrainsMonoNL Nerd Font Mono**.

## Install

Dependencies: Python 3, `python-gobject`, and `gtk4`. The note window is a local GTK process. It does not sign in and it does not use the network.

Waybar. `./install.sh` changes your Waybar and Hyprland config only when you run it. It backs up both files, links `~/.local/bin/eurekabutwwkd`, and inserts `custom/eurekabutwwkd` on signal `14`, right after `custom/eureka`. It reloads Hyprland and restarts Waybar. It does not write under `~/.local/share/omarchy`.

```sh
cd ~/Projects/eurekabutwwkd-widget
./install.sh
```

- Left click the chip: paste a note. **Paste**, **Save**, or Ctrl+Enter.
- **Copy** (top left) puts the whole note on the clipboard through `wl-copy`, so it is still there after the post-it closes.
- **All notes**, or right click the chip: the list.
- Click a row to open that note. **Delete** asks you to click **Confirm**.

## Remove

```sh
./uninstall.sh
omarchy plugin remove io.github.veigapunk.eurekabutwwkd
```

`./uninstall.sh` removes the Waybar module, the window rule, and the launcher symlink. Notes in `$XDG_DATA_HOME/eurekabutwwkd/` stay where they are.

## Plugin repo

This repository is the plugin. Keep personal notes out of it. Commits belong to the plugin, not to `notes.json`.
