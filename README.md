# carbonian.org

The site of [Carbonian](https://github.com/carbonian-org/carbonian): three static pages, no framework, no web
fonts, nothing from a CDN (it is also shipped inside `carbonian-theme` as Firefox's start page, so it must work
offline).

- `index.html`: the experience: principles, the shell, the configuration convention, palette and screen effects,
  the rice and the patches, the notebook, the utilities, boot to shutdown, ports, install.
- `pi.html`: Carbonian on the Raspberry Pi 2. `tested.html`: the machines it has run on, and the survey's privacy.
- `style.css`: layout and roles only. `palette.css`: the colours (generated, see below). `slots.js`: image slots.
- Media: the recordings (`*.mp4`, `*.webm`, posters), the screenshots (`shot-*.webp`, see `SHOTS.md`) and
  `stats.json`, the archive's numbers.
- `deploy.sh` publishes the pages and the media; `stats.sh` writes `stats.json` from the archive (the factory runs
  it when it publishes).

## Colours: Forest, generated

Every page wears **Forest**, one of the system's palettes (a dark green night, jade `#4fbf8a` for the accent). The
colours are not typed by hand: `tools/site-palette.py` reads the palette files of the carbonian repository
(`branding/palette/palettes/*.toml`) with the same library that renders the system's colour files
(`branding/python3-carbonian`, `carbonian.palette`), and writes

- `palette.css`: the page's roles (`--bg` is ANSI black, `--fg` white, `--accent` magenta, `--surface`, `--line` and
  the other tones), plus one `.pal-NAME` class per palette for the swatches of all eight;
- `carbonian-crystal.svg`: `docs/carbonian-crystal.svg` (drawn in Oliva) turned to Forest's accent.

After a palette changes, run it again and commit the two files:

    python3 tools/site-palette.py --carbonian ~/src/carbonian    # --palette NAME for another palette

It prints the WCAG contrast of the text roles (body text 11.8:1, muted text 6.0:1 on the background).

## Manual pages

`man/` is every manual page the system installs, as pages of the site: `tools/man-pages.py` reads them from the
carbonian and shell repositories (branding packages' `usr/share/man`, `devtools/**/man`, `map/man`, the shell's
`*/man`), renders each with mandoc (references between pages become links) and writes `man/index.html`, the
list by section with each page's description and package, searchable as you type (`#q=WORDS` in the address keeps
a search). Every page can be read in any of the system's palettes: the picker at the top (kept in the browser),
or `?palette=NAME` in the address, so the system can open the manual in the palette it is using; `palette.css`
carries every palette's roles for this (`:root[data-palette=NAME]`, from `tools/site-palette.py`). Run it again
after a manual page changes and commit `man/`:

    python3 tools/man-pages.py --carbonian ~/src/carbonian --shell ~/src/shell    # needs mandoc

## Screenshots

Each picture has a slot with a stable file name (`shot-desktop.webp`, ...). A slot whose file is missing shows a
labelled box instead of a broken image; some fall back to an older picture. `SHOTS.md` lists the slots, what each
should show, and how to add one. The recordings are real sessions on a PC and on a Raspberry Pi 2, in real time,
recorded before the site moved to Forest.

MIT, see `LICENSE`.
