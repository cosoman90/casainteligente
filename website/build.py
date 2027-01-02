# -*- coding: utf-8 -*-
"""
Build estático del sitio CasaInteligente.

Renderiza las plantillas Jinja2 con los datos de website/data/sample-products.json
y genera el sitio completo en website/dist/, listo para desplegar en Netlify
(u otro hosting de estáticos).

Uso:  python build.py
"""

import html as html_lib
import json
import os
import re
import shutil
from datetime import date
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup

WEB_ROOT = Path(__file__).resolve().parent
TEMPLATES = WEB_ROOT / "templates"
DATA_FILE = WEB_ROOT / "data" / "sample-products.json"
LEGAL_DIR = WEB_ROOT.parent / "legal"
DIST = WEB_ROOT / "dist"
TODAY = date.today().isoformat()
ES_MONTHS = [
    "enero",
    "febrero",
    "marzo",
    "abril",
    "mayo",
    "junio",
    "julio",
    "agosto",
    "septiembre",
    "octubre",
    "noviembre",
    "diciembre",
]
ES_TODAY = f"{ES_MONTHS[date.today().month - 1]} {date.today().year}"
# Clave IndexNow (Bing/Yandex). Pública por diseño: se sirve en /<key>.txt
INDEXNOW_KEY = "18e7b74bfa864a6285d568036d49b374"

# Precios de referencia (cuando no están en la data). Editables.
# Validados Amazon.es ene 2027 — actualizar antes de publicar.
# Claves = último segmento de review_url (p.ej. /mejor-aspiradora-robot/roborock-s8-pro-ultra -> roborock-s8-pro-ultra)
PRICE_HINT = {
    "roborock-s8-pro-ultra": "Agotada",
    "xiaomi-x20-plus": "348,44€",
    "cecotec-conga-9990": "267,30€",
    "roborock-qrevo-edge-2": "499,99€",
    "ninja-foodi-dual-zone": "206,52€",
    "cosori-6-2l-ventana": "79,99€",
    "ninja-foodi-horno-10-en-1": "299,00€",
    "cecotec-cecofry-fantastik-4000": "79,00€",
    "delonghi-dinamica-plus": "579,00€",
    "delonghi-magnifica-s": "299,90€",
    "delonghi-rivelia": "629,90€",
    "tado-x-cableado-kit": "157,42€",
    "sensor-fugas-agua": "Consultar precio",
    "enchufes-inteligentes-pack": "9,25€",
}

with open(DATA_FILE, encoding="utf-8") as f:
    DATA = json.load(f)

SITE = DATA["site_config"]
# Permite sobreescribir la URL pública sin tocar la data (p.ej. en GitHub Pages).
SITE["site_url"] = os.environ.get("SITE_URL", SITE["site_url"]).rstrip("/")
CATEGORIES = DATA["categories"]
env = Environment(loader=FileSystemLoader(str(TEMPLATES)), autoescape=True)
env.globals["range"] = range

PAGES = []  # rutas URL emitidas, para sitemap


def emit(url_path, rendered):
    """url_path: '/', '/categorias/x', '/404'..."""
    if url_path == "/404":
        target = DIST / "404.html"
    else:
        rel = url_path.strip("/")
        target = DIST / rel / "index.html" if rel else DIST / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    PAGES.append(url_path)


_EXT_RE = re.compile(
    r"\.(css|js|svg|png|jpe?g|webp|gif|ico|xml|txt|json|pdf|webmanifest)$", re.I
)


def _with_slash(path):
    if path == "/" or path.endswith("/"):
        return path
    if path == "/404" or _EXT_RE.search(path):
        return path
    return path + "/"


def _normalize_internal_links():
    """Añade / final a href/src/action absolutos internos (GitHub Pages
    sirve directorios con barra; sin ella cada navegación es un 301)."""
    attr_re = re.compile(r'((?:href|src|action)=")(/[^"#?]*)(")')
    for html_file in DIST.rglob("*.html"):
        text = html_file.read_text(encoding="utf-8")

        def repl(m):
            path = m.group(2)
            if path.startswith("//") or path.startswith("/assets/"):
                return m.group(0)
            return m.group(1) + _with_slash(path) + m.group(3)

        new = attr_re.sub(repl, text)
        if new != text:
            html_file.write_text(new, encoding="utf-8")


def base_ctx(page_title, meta_description, path, current_page=""):
    stripped = path.strip("/")
    url_path = f"/{stripped}/" if stripped else "/"
    if path == "/404":
        url_path = "/404"  # se sirve como /404.html, sin canonical de directorio
    return {
        "site_name": SITE["site_name"],
        "site_tagline": SITE["site_tagline"],
        "site_url": SITE["site_url"].rstrip("/"),
        "author_name": SITE["author_name"],
        "social_links": SITE["social_links"],
        "affiliate_disclosure": SITE["affiliate_disclosure"],
        "current_year": SITE.get("current_year", 2024),
        "page_title": page_title,
        "meta_description": meta_description,
        "og_image": SITE["site_url"].rstrip("/") + "/assets/images/og-default.svg",
        "canonical_url": SITE["site_url"].rstrip("/") + url_path,
        "current_page": current_page,
    }


def render(template_name, ctx):
    return env.get_template(template_name).render(**ctx)


def top_products():
    products = []
    for cat in CATEGORIES:
        b = cat["best_overall"]
        slug = b["review_url"].rstrip("/").split("/")[-1]
        products.append(
            {
                "badge": "🏆 Mejor en General",
                "category": cat["name"],
                "title": b["name"],
                "summary": b["summary"],
                "rating": b["rating"],
                "price": PRICE_HINT.get(slug, "Consultar precio"),
                "review_url": b["review_url"],
                "key_specs": b["key_specs"],
            }
        )
    return products


def all_guides():
    guides = []
    for cat in CATEGORIES:
        for g in cat["guides"]:
            guides.append({**g, "category": cat["name"], "category_slug": cat["slug"]})
    guides.sort(key=lambda g: g["date"], reverse=True)
    return guides


# ---------- Markdown mínimo (legal) ----------


def _inline(t):
    t = html_lib.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t


def md_to_html(text):
    title = ""
    m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    if m:
        title = m.group(1).strip()
        text = text[: m.start()] + text[m.end() :]
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        if not block.strip():
            continue
        lines = block.split("\n")
        stripped = [l.strip() for l in lines]
        # Tabla markdown
        if len(lines) >= 2 and all(l.startswith("|") for l in stripped):
            sep = stripped[1]
            if set(sep) <= set("|-: "):
                head = [c.strip() for c in stripped[0].strip("|").split("|")]
                rows = [
                    [c.strip() for c in l.strip("|").split("|")] for l in stripped[2:]
                ]
                t = (
                    ["<table><thead><tr>"]
                    + [f"<th>{_inline(c)}</th>" for c in head]
                    + ["</tr></thead><tbody>"]
                )
                for r in rows:
                    t.append(
                        "<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>"
                    )
                t.append("</tbody></table>")
                out.append("".join(t))
                continue
        first = stripped[0]
        if first.startswith("#### "):
            out.append(f"<h4>{_inline(first[5:])}</h4>")
            continue
        if first.startswith("### "):
            out.append(f"<h3>{_inline(first[4:])}</h3>")
            continue
        if first.startswith("## "):
            out.append(f"<h2>{_inline(first[3:])}</h2>")
            continue
        if first in ("---", "***", "___"):
            out.append("<hr>")
            continue
        if all(re.match(r"^[-*]\s+", l) for l in stripped):
            cleaned = [re.sub(r"^[-*]\s+", "", l) for l in stripped]
            items = "".join(f"<li>{_inline(c)}</li>" for c in cleaned)
            out.append(f"<ul>{items}</ul>")
            continue
        if all(re.match(r"^\d+\.\s+", l) for l in stripped):
            cleaned = [re.sub(r"^\d+\.\s+", "", l) for l in stripped]
            items = "".join(f"<li>{_inline(c)}</li>" for c in cleaned)
            out.append(f"<ol>{items}</ol>")
            continue
        # Blockquote
        if all(l.startswith(">") for l in stripped):
            cleaned = [l[1:].strip() for l in stripped]
            content = " ".join(_inline(c) for c in cleaned)
            out.append(f"<blockquote><p>{content}</p></blockquote>")
            continue
        out.append(f"<p>{' '.join(_inline(l) for l in stripped)}</p>")
    return title, "\n".join(out)


# ---------- Build ----------


def make_apple_touch_icon(target_path):
    """Genera apple-touch-icon.png 180x180 (check blanco sobre azul) con stdlib."""
    import struct
    import zlib

    W = H = 180
    BG, FG = (37, 99, 235), (255, 255, 255)
    CHECK = [(48, 92), (78, 122), (138, 56)]
    THICK = 9

    def d_seg(px, py, ax, ay, bx, by):
        vx, vy = bx - ax, by - ay
        wx, wy = px - ax, py - ay
        c1 = vx * wx + vy * wy
        if c1 <= 0:
            return ((px - ax) ** 2 + (py - ay) ** 2) ** 0.5
        c2 = vx * vx + vy * vy
        if c2 <= c1:
            return ((px - bx) ** 2 + (py - by) ** 2) ** 0.5
        t = c1 / c2
        return ((px - (ax + t * vx)) ** 2 + (py - (ay + t * vy)) ** 2) ** 0.5

    rows = []
    for y in range(H):
        row = bytearray([0])
        for x in range(W):
            d = min(
                d_seg(x, y, *CHECK[0], *CHECK[1]), d_seg(x, y, *CHECK[1], *CHECK[2])
            )
            row += bytes(FG if d <= THICK else BG)
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(typ, data):
        return (
            struct.pack(">I", len(data))
            + typ
            + data
            + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
        )

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    target_path.write_bytes(png)


def main():
    if DIST.exists():
        try:
            shutil.rmtree(DIST)
        except PermissionError:
            # OneDrive puede bloquear directorios: limpiar archivo a archivo.
            for f in sorted(DIST.rglob("*"), key=lambda p: len(p.parts), reverse=True):
                try:
                    if f.is_file() or f.is_symlink():
                        f.unlink()
                    elif f.is_dir():
                        f.rmdir()
                except OSError:
                    pass
    DIST.mkdir(parents=True, exist_ok=True)

    # Copiar assets
    assets_src = WEB_ROOT / "assets"
    if assets_src.exists():
        shutil.copytree(assets_src, DIST / "assets", dirs_exist_ok=True)

    # Imágenes por defecto
    images = DIST / "assets" / "images"
    images.mkdir(parents=True, exist_ok=True)
    (images / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#2563eb"/><path d="M8 16L14 22L24 10" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>',
        encoding="utf-8",
    )
    (images / "og-default.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#0f172a"/><text x="600" y="280" text-anchor="middle" font-family="Inter,Arial" font-size="120" font-weight="700" fill="#ffffff">CasaInteligente</text><text x="600" y="380" text-anchor="middle" font-family="Inter,Arial" font-size="44" fill="#93c5fd">Analisis honestos para tu hogar</text></svg>',
        encoding="utf-8",
    )
    make_apple_touch_icon(images / "apple-touch-icon.png")

    tp = top_products()
    guides = all_guides()
    home_guides = [{**g, "formatted_date": g["formatted_date"]} for g in guides[:4]]

    # Home
    ctx = base_ctx(
        "Mejores Productos para tu Hogar — Análisis Honestos",
        "Análisis honestos de aspiradoras robot, freidoras de aire, cafeteras superautomáticas y domótica. Comparativas, guías y mejores ofertas en España.",
        "/",
        current_page="home",
    )
    ctx.update(
        {
            "featured_categories": [
                {
                    "icon": c["icon"],
                    "name": c["name"],
                    "count": c["analyzed_count"],
                    "url": f"/categorias/{c['slug']}",
                }
                for c in CATEGORIES
            ],
            "top_products": tp,
            "latest_guides": home_guides,
        }
    )
    emit("/", render("home.html", ctx))

    # Listado de categorías
    ctx = base_ctx(
        "Categorías",
        "Explora nuestras categorías: aspiradoras robot, freidoras de aire, cafeteras superautomáticas y domótica básica.",
        "/categorias/",
        current_page="categories",
    )
    ctx.update({"all_categories": CATEGORIES})
    emit("/categorias/", render("listing.html", ctx))

    # Páginas de categoría
    for cat in CATEGORIES:
        ctx = base_ctx(
            f"Mejores {cat['name']} — Análisis y Guías",
            f"Los mejores {cat['name'].lower()} de {SITE.get('current_year', 2026)}: análisis honestos, comparativas y guías de compra. {cat['analyzed_count']}+ modelos analizados.",
            f"/categorias/{cat['slug']}/",
            current_page="categories",
        )
        ctx.update({"category": cat})
        emit(f"/categorias/{cat['slug']}", render("category.html", ctx))

    # Review completo (sample)
    review = DATA["sample_review"]["product"]
    ctx = base_ctx(
        review["title"],
        review["summary"][:160],
        review["review_url"],
        current_page="review",
    )
    ctx.update({"product": review})
    emit(review["review_url"], render("product-review.html", ctx))
    FULL_REVIEW = review["review_url"].rstrip("/")

    # Stub adicional para la URL referenciada desde "Productos relacionados"
    extra = [
        {
            "title": "Dreame L20 Ultra: Análisis",
            "rating": 4.7,
            "summary": "El rival directo del Roborock S8 Pro Ultra: 7000 Pa, LiDAR + cámara y base todo-en-uno por ~1000€.",
            "key_specs": ["7000 Pa", "LiDAR + Cámara", "Base todo-en-uno"],
            "affiliate_url": "https://www.amazon.es/s?k=Dreame+L20+Ultra&tag=casainteligente01-21",
            "badge": "🥊 Rival directo",
        }
    ]
    for e in extra:
        stub = {
            "title": e["title"],
            "category_name": "Aspiradoras Robot",
            "category_slug": "aspiradoras-robot",
            "rating": e["rating"],
            "summary": e["summary"],
            "key_specs": e["key_specs"],
            "affiliate_url": e["affiliate_url"],
            "badge": e["badge"],
        }
        url = "/mejor-aspiradora-robot/dreame-l20-ultra"
        ctx = base_ctx(e["title"], e["summary"][:160], url, current_page="review")
        ctx.update({"stub": stub})
        emit(url, render("review_stub.html", ctx))

    # Stubs de reviews (best_overall + other_picks) que no tienen review completa
    for cat in CATEGORIES:
        candidates = []
        b = cat["best_overall"]
        candidates.append(
            {
                "badge": "🏆 Mejor en General",
                "name": b["name"],
                "summary": b["summary"],
                "rating": b["rating"],
                "key_specs": b["key_specs"],
                "affiliate_url": b["affiliate_url"],
                "image_alt": b["image_alt"],
                "review_url": b["review_url"],
            }
        )
        for p in cat["other_picks"]:
            candidates.append(
                {
                    "badge": p["badge"],
                    "name": p["name"],
                    "summary": p["summary"],
                    "rating": p["rating"],
                    "key_specs": p["key_specs"],
                    "affiliate_url": p["affiliate_url"],
                    "image_alt": p["image_alt"],
                    "review_url": p["review_url"],
                }
            )
        for c in candidates:
            if c["review_url"].rstrip("/") == FULL_REVIEW:
                continue
            stub = {
                "title": c["name"],
                "category_name": cat["name"],
                "category_slug": cat["slug"],
                "rating": c["rating"],
                "summary": c["summary"],
                "key_specs": c["key_specs"],
                "affiliate_url": c["affiliate_url"],
                "badge": c["badge"],
            }
            ctx = base_ctx(
                f"{c['name']}: Análisis",
                c["summary"][:160],
                c["review_url"],
                current_page="review",
            )
            ctx.update({"stub": stub})
            emit(c["review_url"], render("review_stub.html", ctx))

    # Mejores (agregador)
    ctx = base_ctx(
        f"Los Mejores de {SITE.get('current_year', 2026)}",
        f"Un ganador por categoría: las mejores aspiradoras robot, freidoras, cafeteras y dispositivos de domótica en {SITE.get('current_year', 2026)}.",
        "/mejores/",
        current_page="best",
    )
    ctx.update({"top_products": tp})
    emit("/mejores", render("mejores.html", ctx))

    # Stubs de guías
    for g in guides:
        stub = {
            "title": g["title"],
            "type": g["type"],
            "excerpt": g["excerpt"],
            "date": g["date"],
            "formatted_date": g["formatted_date"],
            "read_time": g["read_time"],
            "category_name": g["category"],
            "category_slug": g["category_slug"],
        }
        ctx = base_ctx(g["title"], g["excerpt"][:160], g["url"], current_page="guides")
        ctx.update({"stub": stub})
        emit(g["url"], render("guide_stub.html", ctx))

    # Stubs de comparativas
    for cat in CATEGORIES:
        for comp in cat["comparisons"]:
            stub = {
                "winner": comp["winner"],
                "winner_score": comp["winner_score"],
                "runner_up": comp["runner_up"],
                "runner_up_score": comp["runner_up_score"],
                "verdict": comp["verdict"],
                "category_name": cat["name"],
                "category_slug": cat["slug"],
            }
            ctx = base_ctx(
                f"{comp['winner']} vs {comp['runner_up']}",
                comp["verdict"][:160],
                comp["url"],
                current_page="compare",
            )
            ctx.update({"stub": stub})
            emit(comp["url"], render("comparison_stub.html", ctx))

    # Legales
    legal_map = [
        ("aviso-legal.md", "/aviso-legal", "Aviso Legal"),
        ("politica-privacidad.md", "/politica-privacidad", "Política de Privacidad"),
        ("politica-cookies.md", "/politica-cookies", "Política de Cookies"),
        ("divulgacion-afiliados.md", "/afiliados", "Divulgación de Afiliados"),
    ]
    for filename, url, fallback_title in legal_map:
        src = LEGAL_DIR / filename
        if not src.exists():
            print(f"  AVISO: falta legal/{filename}, se omite")
            continue
        title, body = md_to_html(src.read_text(encoding="utf-8"))
        ctx = base_ctx(
            title or fallback_title,
            f"{title or fallback_title} de {SITE['site_name']}.",
            url,
        )
        ctx.update(
            {
                "legal_title": title or fallback_title,
                "legal_content": Markup(body),
                "last_revision": ES_TODAY.capitalize(),
            }
        )
        emit(url, render("legal.html", ctx))

    # Contacto, gracias, 404
    ctx = base_ctx(
        "Contacto",
        f"Contacta con el equipo de {SITE['site_name']}.",
        "/contacto/",
        current_page="contact",
    )
    emit("/contacto", render("contacto.html", ctx))

    ctx = base_ctx("¡Recibido!", "Gracias por escribirnos.", "/gracias/")
    emit("/gracias", render("gracias.html", ctx))

    ctx = base_ctx("Página no encontrada", "La página que buscas no existe.", "/404")
    # Guías index
    ctx = base_ctx(
        "Guías de Compra",
        "Todas las guías de compra para elegir el mejor producto: aspiradoras robot, freidoras de aire, cafeteras superautomáticas y domótica.",
        "/guias/",
        current_page="guides",
    )
    ctx.update({"all_guides": all_guides()})
    emit("/guias/", render("guias.html", ctx))

    emit("/404", render("404.html", ctx))

    # robots.txt + sitemap.xml
    site_url = SITE["site_url"].rstrip("/")
    (DIST / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /gracias\n\nSitemap: {site_url}/sitemap.xml\n",
        encoding="utf-8",
    )

    urls = sorted(
        {
            (p if p == "/" or p.endswith("/") else p + "/")
            for p in PAGES
            if p not in ("/404", "/gracias")
        }
    )
    sm = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for p in urls:
        sm.append(f"  <url><loc>{site_url}{p}</loc><lastmod>{TODAY}</lastmod></url>")
    sm.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (DIST / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    _normalize_internal_links()

    print(f"OK — {len(PAGES)} páginas generadas en {DIST}")


if __name__ == "__main__":
    main()
