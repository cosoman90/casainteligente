# -*- coding: utf-8 -*-
"""
Build para GitHub Pages (project page: usuario.github.io/<repo>/).

GitHub Pages sirve el sitio bajo un prefijo de ruta (p.ej. /casainteligente),
pero las plantillas generan rutas absolutas desde la raíz (/assets/..., /categorias/...).
Este script:

  1. Ejecuta el build normal con SITE_URL apuntando a la URL de Pages.
  2. Reescribe los enlaces absolutos de los HTML/CSS para anteponer PAGES_BASE.
  3. Añade .nojekyll (desactiva Jekyll; somos HTML estático puro).

Uso:
  set PAGES_BASE=/casainteligente
  set SITE_URL=https://<usuario>.github.io/casainteligente
  python website/pages_build.py
"""

import os
import sys
from pathlib import Path

WEB_ROOT = Path(__file__).resolve().parent
DIST = WEB_ROOT / "dist"

PAGES_BASE = os.environ.get("PAGES_BASE", "/casainteligente").rstrip("/")
SITE_URL = os.environ.get(
    "SITE_URL", "https://<usuario>.github.io" + PAGES_BASE
).rstrip("/")

os.environ["SITE_URL"] = SITE_URL

sys.path.insert(0, str(WEB_ROOT))
import build  # noqa: E402  (build ejecuta main() solo como script)


def main():
    build.main()

    if PAGES_BASE:
        replacements = [
            ('href="/', f'href="{PAGES_BASE}/'),
            ('src="/', f'src="{PAGES_BASE}/'),
            ('action="/', f'action="{PAGES_BASE}/'),
            ("url(/", f"url({PAGES_BASE}/"),
        ]
        for html_file in DIST.rglob("*.html"):
            text = html_file.read_text(encoding="utf-8")
            new = text
            for old, new_prefix in replacements:
                new = new.replace(old, new_prefix)
            if new != text:
                html_file.write_text(new, encoding="utf-8")
        css = DIST / "assets" / "css" / "style.css"
        if css.exists():
            text = css.read_text(encoding="utf-8")
            new = text.replace("url(/", f"url({PAGES_BASE}/")
            if new != text:
                css.write_text(new, encoding="utf-8")

    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    print(f"OK — build para GitHub Pages listo en {DIST} (base={PAGES_BASE or '/'})")


if __name__ == "__main__":
    main()
