#!/usr/bin/env python3
"""Make a single, self-contained HTML file to share with engineering.

Prototypes link shared files (design-system/tokens.css, fonts/inter.css, assets/*.png).
This inlines every local stylesheet and image so the output opens offline, on its own.

Usage:  python3 tools/build.py features/sell-anytime/prototype.html [more files...]
Output: dist/<feature>-<file>.html   (dist/ is git-ignored)
"""
import base64, mimetypes, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def is_local(ref):
    return not re.match(r"^(https?:|data:|//|#|mailto:)", ref)


def data_uri(path):
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def build(src):
    src = pathlib.Path(src).resolve()
    base = src.parent
    html = src.read_text()

    def css_link(m):
        href = m.group(1)
        if not is_local(href):
            return m.group(0)
        p = (base / href).resolve()
        return f"<style>\n{p.read_text()}\n</style>"

    html = re.sub(r'<link\s+rel="stylesheet"\s+href="([^"]+)"\s*/?>', css_link, html)

    # Any quoted local image path (src="…", url('…'), or a string in a script) becomes a data URI.
    def img(m):
        q, ref = m.group(1), m.group(2)
        path = (base / ref).resolve()
        if not is_local(ref) or not path.is_file():
            return m.group(0)
        return f"{q}{data_uri(path)}{q}"

    html = re.sub(r'(["\'])([^"\'\s<>]+\.(?:png|jpe?g|webp|svg|gif))\1', img, html)

    missing = [r for r in re.findall(r'(?:src|href)="([^"]+)"', html) if is_local(r) and "${" not in r and not r.startswith("javascript")]
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{src.parent.name}-{src.name}"
    out.write_text(html)
    print(f"{out.relative_to(ROOT)}  ({out.stat().st_size // 1024} KB)")
    for r in missing:
        print(f"  warning: still links {r}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for f in sys.argv[1:]:
        build(f)
