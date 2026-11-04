#!/usr/bin/python3 -I
"""man-pages.py: Carbonian's manual pages as pages of the site (man/), from the repositories' sources.

    python3 tools/man-pages.py --carbonian ~/src/carbonian --shell ~/src/shell

Every manual page the system installs (branding/<package>/usr/share/man, devtools/**/man, map/man in the carbonian
repository; the shell repository's */man) becomes man/<name>.<section>.html through mandoc (references between
pages become links), and man/index.html lists them by section with each page's one-line description and the
package that installs it. The pages wear the site's palette (man/man.css over palette.css). Run it again after a
manual page changes and commit man/; deploy.sh publishes it with the rest of the site.
"""
import argparse, html, os, re, shutil, subprocess, sys

SECTIONS = {'1': 'Commands', '5': 'Configuration files', '7': 'Overviews', '8': 'System commands'}
# the palette a reader chose: ?palette=NAME (the system can open the manual in its own) or the last one picked,
# kept in localStorage; set before the page paints, so it never flashes Forest first (palette.css has every palette)
EARLY = ('<script>(function(){try{var u=new URLSearchParams(location.search).get("palette");'
         'var p=u||localStorage.getItem("carbonian-palette");if(u)localStorage.setItem("carbonian-palette",u);'
         'if(p)document.documentElement.dataset.palette=p;}catch(e){}})();</script>')
MAN = re.compile(r'^(?P<name>[A-Za-z0-9_.+-]+)\.(?P<sec>[1-8])$')


def sources(carbonian, shell):
    """(path, name, section, package) of every manual page source."""
    found = []
    for root, dirs, files in os.walk(carbonian):
        dirs[:] = [d for d in dirs if d not in ('.git', 'target', 'vendor', 'factory', 'kernel')]
        rel = os.path.relpath(root, carbonian).split(os.sep)
        if 'man' not in rel and not (rel[:1] == ['devtools'] and any(MAN.match(f) for f in files)):
            continue
        for f in files:
            m = MAN.match(f)
            if not m:
                continue
            if rel[:1] == ['branding']:
                pkg = rel[1]
            elif rel[:1] == ['devtools']:
                pkg = 'carbonian-' + rel[1] if rel[1] != 'man' else 'carbonian-devtools'
            elif rel[:1] == ['map']:
                pkg = 'carbonian-map'
            else:
                pkg = rel[0]
            found.append((os.path.join(root, f), m['name'], m['sec'], pkg))
    for root, dirs, files in os.walk(shell):
        dirs[:] = [d for d in dirs if d not in ('.git', 'build', 'subprojects')]
        if os.path.basename(root) != 'man':
            continue
        sub = os.path.relpath(root, shell).split(os.sep)[0]
        pkg = 'carbonian-shell' if sub == 'shell' else 'carbonian-' + sub
        for f in files:
            m = MAN.match(f)
            if m:
                found.append((os.path.join(root, f), m['name'], m['sec'], pkg))
    # one page per name.section (a page in two places: the first found, the branding tree's)
    seen, out = set(), []
    for s in sorted(found, key=lambda x: (x[2], x[1], x[0])):
        if (s[1], s[2]) not in seen:
            seen.add((s[1], s[2]))
            out.append(s)
    return out


def describe(path):
    """The page's NAME line description, as `man -k` shows it."""
    text = subprocess.run(['mandoc', '-T', 'utf8', path], capture_output=True, text=True).stdout
    text = re.sub(r'.\x08', '', text)
    m = re.search(r'^NAME\s*\n\s+(.+?)(?:\n\s*\n|\nSYNOPSIS)', text, re.S | re.M)
    line = ' '.join(m.group(1).split()) if m else ''
    return line.split(' - ', 1)[1] if ' - ' in line else line.split(' — ', 1)[-1]


def palettes(site):
    """The palettes palette.css has roles for (tools/site-palette.py writes them)."""
    return re.findall(r':root\[data-palette="([a-z0-9-]+)"\]', open(os.path.join(site, 'palette.css')).read())


PICK_JS = """// the palette picker of the manual pages (tools/man-pages.py): the choice is kept for every page
(function () {
  var sel = document.getElementById('palette'); if (!sel) return;
  sel.value = document.documentElement.dataset.palette || sel.dataset.default;
  sel.addEventListener('change', function () {
    document.documentElement.dataset.palette = sel.value;
    try { localStorage.setItem('carbonian-palette', sel.value); } catch (e) {}
  });
})();
"""

CSS = """/* Carbonian's manual pages on the site: mandoc's HTML in the site's palette (tools/man-pages.py) */
html { background: var(--bg); color: var(--fg); }
body { max-width: 52rem; margin: 2rem auto; padding: 0 1.2rem; font: 15px/1.55 ui-monospace, "JetBrains Mono", monospace; }
a { color: var(--accent); text-decoration: none; } a:hover { text-decoration: underline; }
table.head, table.foot { width: 100%; color: var(--muted, var(--fg)); opacity: .8; border-collapse: collapse; }
td.head-rtitle, td.foot-os { text-align: right; } td.head-vol { text-align: center; }
h1, h2, h3, .Sh, .Ss { color: var(--accent); font-size: 1rem; margin: 1.6rem 0 .4rem; letter-spacing: .04em; }
.Nm, b, .Cm, .Fl { color: var(--fg); font-weight: bold; } i, .Ar, .Va { color: var(--accent); font-style: italic; }
.Bd, pre { background: var(--surface, rgba(255,255,255,.04)); padding: .5rem .8rem; border-left: 2px solid var(--line, var(--accent)); overflow-x: auto; }
dl.Bl-tag dt, dl dt { margin-top: .6rem; } dl dd { margin-left: 2rem; }
.carbonian-nav { margin-bottom: 1.5rem; font-size: .9rem; display: flex; align-items: center; gap: .4rem; flex-wrap: wrap; }
.carbonian-nav .pick { margin-left: auto; opacity: .85; }
.carbonian-nav select { font: inherit; color: var(--fg); background: var(--surface); border: 1px solid var(--line);
  border-radius: 6px; padding: .15rem .4rem; } table.index { border-collapse: collapse; width: 100%; }
table.index td { padding: .25rem .8rem .25rem 0; vertical-align: top; border-bottom: 1px solid var(--line, #333); }
table.index td.pkg { color: var(--muted, var(--fg)); opacity: .75; white-space: nowrap; }
table.index td.name { white-space: nowrap; }
header.man { display: flex; align-items: center; gap: 1rem; margin-bottom: .4rem; }
header.man img { width: 42px; height: 42px; }
header.man h1 { margin: 0; font-size: 1.4rem; color: var(--fg); letter-spacing: 0; }
p.lead { opacity: .85; margin: .2rem 0 1.2rem; }
input.search { width: 100%; box-sizing: border-box; padding: .65rem .9rem; font: inherit; color: var(--fg);
  background: var(--surface, rgba(255,255,255,.05)); border: 1px solid var(--line, #444); border-radius: 8px; outline: none; }
input.search:focus { border-color: var(--accent); }
nav.sections { margin: .8rem 0 0; font-size: .9rem; } nav.sections a { margin-right: 1rem; }
.count { opacity: .7; font-size: .85rem; margin-left: .4rem; } .none { opacity: .7; display: none; margin-top: 1rem; }
mark { background: transparent; color: var(--accent); font-weight: bold; }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--carbonian', required=True)
    ap.add_argument('--shell', required=True)
    ap.add_argument('--out', default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'man'))
    a = ap.parse_args()
    if not shutil.which('mandoc'):
        sys.exit('man-pages.py: needs mandoc (sudo apt install mandoc)')
    pages = sources(os.path.expanduser(a.carbonian), os.path.expanduser(a.shell))
    if os.path.isdir(a.out):
        shutil.rmtree(a.out)
    os.makedirs(a.out)
    # the palettes are copied into man.css, not @imported: an edge or browser cache kept the old palette.css (without
    # the palettes' roles) and the picker changed nothing (03/11). Every link carries its content's hash (?v=): a change
    # is a new address, so no cache serves an old one
    site = os.path.dirname(os.path.abspath(a.out))
    man_css = open(os.path.join(site, 'palette.css')).read() + '\n' + CSS
    import hashlib
    v_css = hashlib.sha256(man_css.encode()).hexdigest()[:10]
    v_js = hashlib.sha256(PICK_JS.encode()).hexdigest()[:10]
    with open(os.path.join(a.out, 'man.css'), 'w') as f:
        f.write(man_css)
    with open(os.path.join(a.out, 'palette.js'), 'w') as f:
        f.write(PICK_JS)
    pals = palettes(os.path.dirname(os.path.abspath(a.out)))
    pick = ('<label class="pick">palette <select id="palette" data-default="forest">'
            + ''.join(f'<option value="{n}">{n.capitalize()}</option>' for n in pals) + '</select></label>')
    nav = ('<div class="carbonian-nav"><a href="../index.html">carbonian.org</a> / <a href="index.html">manual pages</a>'
           + pick + '</div>')
    rows = {}
    for path, name, sec, pkg in pages:
        r = subprocess.run(['mandoc', '-T', 'html', '-O', f'style=man.css?v={v_css},man=%N.%S.html', path],
                           capture_output=True, text=True)
        if r.returncode > 2 or not r.stdout:   # mandoc: 1-2 are warnings and errors it rendered through
            print(f'man-pages.py: {path}: mandoc failed: {r.stderr.strip()[:200]}', file=sys.stderr)
            continue
        page = r.stdout.replace('</head>', EARLY + '\n</head>', 1).replace('<body>', '<body>\n' + nav, 1)
        page = page.replace('</body>', f'<script src="palette.js?v={v_js}"></script>\n</body>', 1)
        with open(os.path.join(a.out, f'{name}.{sec}.html'), 'w') as f:
            f.write(page)
        rows.setdefault(sec, []).append((name, describe(path), pkg))
    total = sum(len(v) for v in rows.values())
    pkgs = len({p for v in rows.values() for _, _, p in v})
    body = [f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>Carbonian manual pages</title>\n<link rel="stylesheet" href="man.css?v={v_css}">\n{EARLY}\n</head>\n<body>\n'
            f'<div class="carbonian-nav"><a href="../index.html">carbonian.org</a>{pick}</div>\n'
            f'<header class="man"><img src="../carbonian-crystal.svg" alt=""><h1>Carbonian manual pages</h1></header>\n'
            f'<p class="lead">Every command and configuration file Carbonian installs, as <code>man</code> shows it on the '
            f'system: {total} pages from {pkgs} packages. Type to search by name, description or package.</p>\n'
            f'<input class="search" id="q" type="search" placeholder="search: palette, vr, lock, .conf, carbonian-shell..." autofocus>\n'
            f'<nav class="sections">' + ''.join(f'<a href="#s{s}">{s}. {SECTIONS.get(s, "Section " + s)}</a>' for s in sorted(rows)) + '</nav>\n']
    for sec in sorted(rows):
        body.append(f'<section data-sec="{sec}"><h2 id="s{sec}">{sec}. {SECTIONS.get(sec, "Section " + sec)}'
                    f'<span class="count">{len(rows[sec])}</span></h2>\n<table class="index">\n')
        for name, desc, pkg in sorted(rows[sec]):
            body.append(f'<tr><td class="name"><a href="{html.escape(name)}.{sec}.html">{html.escape(name)}({sec})</a></td>'
                        f'<td class="desc">{html.escape(desc)}</td><td class="pkg">{html.escape(pkg)}</td></tr>\n')
        body.append('</table></section>\n')
    body.append('<p class="none" id="none">Nothing matches.</p>\n')
    # the search: no framework, nothing from a CDN (the site works offline, it is Firefox's start page too)
    body.append("""<script>
const q = document.getElementById('q'), none = document.getElementById('none');
const cells = [...document.querySelectorAll('td.name a, td.desc, td.pkg')];
cells.forEach(c => c.dataset.text = c.textContent);
function esc(s) { return s.replace(/[&<>]/g, ch => ({'&': '&amp;', '<': '&lt;', '>': '&gt;'}[ch])); }
function run() {
  const words = q.value.toLowerCase().split(/\\s+/).filter(Boolean);
  let shown = 0;
  document.querySelectorAll('section').forEach(sec => {
    let n = 0;
    sec.querySelectorAll('tr').forEach(tr => {
      const text = tr.textContent.toLowerCase();
      const ok = words.every(w => text.includes(w));
      tr.style.display = ok ? '' : 'none'; if (ok) n++;
    });
    sec.style.display = n ? '' : 'none'; sec.querySelector('.count').textContent = n; shown += n;
  });
  cells.forEach(c => {
    let h = esc(c.dataset.text);
    words.forEach(w => { const re = new RegExp('(' + w.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&') + ')', 'gi'); h = h.replace(re, '<mark>$1</mark>'); });
    c.innerHTML = h;
  });
  none.style.display = shown ? 'none' : 'block';
  history.replaceState(null, '', q.value ? '#q=' + encodeURIComponent(q.value) : location.pathname);
}
q.addEventListener('input', run);
if (location.hash.startsWith('#q=')) { q.value = decodeURIComponent(location.hash.slice(3)); run(); }
</script>
<script src="palette.js?v=V_JS"></script>
</body>
</html>
""".replace('V_JS', v_js))
    with open(os.path.join(a.out, 'index.html'), 'w') as f:
        f.write(''.join(body))
    print(f'man-pages.py: {sum(len(v) for v in rows.values())} pages in {a.out}')


main()
