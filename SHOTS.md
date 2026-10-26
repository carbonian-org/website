# Screenshots: the slots

Every picture on the pages sits in a slot with a stable file name. Drop a file of that name next to the pages and it
shows; no HTML change is needed. A slot whose file is missing shows a labelled box (the file name and what it should
show), never a broken image; the slots marked *fallback* show an older picture instead, with a note in the caption.

How to make one: the **Forest** palette (`carbonian-palette set forest`, restore yours after), full resolution with
`grim`, no personal or work data on screen, no usernames other than the test user, no LAN addresses (fastfetch's `IP` line, the about widget's address: cover
them). Convert to WebP, at most 1600 px wide (`960x540` is fine for the panel tours), quality about 84:

    python3 -c "from PIL import Image; im=Image.open('in.png').convert('RGB'); im.thumbnail((1600,900)); im.save('shot-x.webp', quality=84, method=6)"

Raw shots arrive on the branch `shots-forest`, folder `incoming/` (never merged into the pages' branch).

| Slot | Page, section | Wanted | Now |
|---|---|---|---|
| `shot-desktop.webp` | index, hero | a rich session in Forest: tmux panes with terminal programs, a docked guest or a plot, quick settings open | Pi 2, `incoming/pi/p-notebook.png`; *fallback* `carbonian-desktop.webp` (Oliva). A PC shot with more on screen would be better |
| `shot-widgets.webp` | index, shell | the widgets panel open | Pi 2 tour, `tour-01-widgets` (address covered) |
| `shot-drawer.webp` | index, shell | the drawer: notifications and calcurse | Pi 2 tour, `tour-02-drawer` (IP covered) |
| `shot-quick.webp` | index, shell | quick settings over the status line | Pi 2 tour, `tour-03-quick` (IP covered) |
| `shot-launcher.webp` | index, shell | the fzf launcher, ideally with a search or a sum typed | Pi 2 tour, `tour-04-launcher` (IP covered) |
| `shot-overview.webp` | index, shell | the overview: spaces live over the wallpaper | Pi 2 tour, `tour-07-overview` |
| `shot-monitor.webp` | index, shell | the hardware monitor panel | Pi 2 tour, `tour-06-monitor` (usernames in htop's list covered) |
| `shot-hotspot.webp` | index, shell | the hot spot panel | Pi 2 tour, `tour-05-hotspot` |
| `shot-guest.webp` | index, shell | a browser (or another graphical program) docked in a tmux pane beside terminals | **missing** |
| `shot-filter.webp` | index, palette & screen | a colour filter on a busy screen (eink or sepia show best) | Pi 2, `p-filter` (grayscale; IP covered). A screen with more colour would show it better |
| `shot-crt.webp` | index, palette & screen | the `tube` style: scanlines, mask, curve | Pi 2, `p-style` (CRT scanlines; IP covered). A tube with its curve, on a busier screen, would show it better |
| `shot-history.webp` | index, rice | tmux copy mode scrolled back over sixel plots (the tmux patch) | G15, `g6-tmux-history` |
| `shot-notebook.webp` | index, notebook | carbonian-notebook: text and figures in order | G15, `g4-nb-sequence` |
| `shot-nvim.webp` | index, notebook | carbonian-nvim on a notebook, the REPL pane with a figure | G15, `g5-nvim-notebook` |
| `shot-gallery.webp` | index, notebook | a carbonian-gallery page | G15, `g1-ggplot` |
| `shot-3d.webp` | index, notebook | a 3D plot being turned in carbonian-view | G15, `g3-3d-live` |
| `shot-boot.webp` | index, nothing in between | the boot shards mid-progress | *fallback* `moment-boot.webp` (Oliva) |
| `shot-login.webp` | index, nothing in between | the login screen with its banner | *fallback* `moment-login.webp` (Oliva) |
| `shot-session.webp` | index, nothing in between | the session right after login | *fallback* `moment-session.webp` (Oliva) |
| `shot-pi.webp` | pi, hero | the Pi 2 session in Forest | Pi 2, `p-desktop` (IP covered) |

Also not in Forest yet: the recordings. `palette-*.webm/mp4` are one tour per palette (`palette-forest` exists and is the
default on the page); the Pi's `carbonian-console` and `carbonian-session` were recorded before the move to Forest.
Unused from `incoming/`: `g2-3d-r` (3D in R), `p-gallery`, `p-nvim`, `tour-00-desktop`, `tour-08-hints` (the hints did
not show in the capture).
