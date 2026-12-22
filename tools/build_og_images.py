#!/usr/bin/env python3
"""
Titel:        Vorschaubilder je Seite (og:image)
Version:      1.1.0
Autor:        Andreas Grundke
Datum:        2026-12-21
Beschreibung: Erzeugt fuer jede Generator-Seite sowie Kontakt und Empfehlungen ein eigenes Vorschaubild
              (1200 x 630, JPG) mit der Ueberschrift der Seite. Aussehen wie assets/img/og-image.png,
              dessen Bausteine (Hintergrund, Streifen, Farben) hier wiederverwendet werden.
Ablauf:       1. Bausteine aus assets/img/og/og-image-generate.py laden
              2. Hintergrund einmal rechnen  3. je Seite Logo, Bereich, Ueberschrift, Adresse zeichnen
              4. nach assets/img/og/<slug>.jpg schreiben (Schraegstriche im Slug werden Bindestriche)
Aufruf:       python tools/build_og_images.py, danach python tools/build_landingpages.py
              (der Generator verlinkt ein Bild nur, wenn die Datei da ist)
Historie:     1.0.0 (2026-12-21) erste Fassung
              1.1.0 (2026-12-22) Schrift wie die Website: Space Grotesk 700 (Ueberschrift), Manrope 700
                    (Zeilen), aus den lokalen Webschriften geschnitten statt Arial Black/Bold
"""
import html
import importlib.util
import re
from pathlib import Path

import tempfile

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image, ImageDraw, ImageFont

import build_landingpages as gen

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("og_basis", ROOT / "assets/img/og/og-image-generate.py")
og = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(og)

LOGO_WIDTH, LOGO_TOP, TAG_TOP = 300, 70, 192
TEXT_WIDTH = 1000
TEXT_TOP, TEXT_BOTTOM = 245, 545
SIZES = range(76, 39, -2)
MAX_LINES = 4
AREAS = (("ratgeber", "Ratgeber"), ("ki-", "KI im Betrieb"))
LINE_HEIGHT = 1.16
HAND = {"kontakt": ("Kontakt", "WhatsApp, Anruf oder E-Mail: So erreichst du mich"),
        "empfehlungen": ("Empfehlungen", "Technik, die ich empfehle und selbst einrichte")}


FONT_CACHE = Path(tempfile.gettempdir()) / "grundke-og-fonts"


def webfont(name: str, weight: int) -> str:
    """Statische TTF aus der lokalen Variable-Webschrift (assets/fonts/<name>-latin.woff2) schneiden,
    damit die Vorschaubilder dieselbe Schrift tragen wie die Website (Markenpruefung M6)."""
    out = FONT_CACHE / f"{name}-{weight}.ttf"
    if not out.exists():
        FONT_CACHE.mkdir(exist_ok=True)
        font = TTFont(ROOT / "assets/fonts" / f"{name}-latin.woff2")
        static = instancer.instantiateVariableFont(font, {"wght": weight})
        static.flavor = None
        static.save(out)
    return str(out)


def plain(text):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).replace("\u00ad", "").split())


def wrap(draw, text, font):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if line and draw.textlength(trial, font=font) > TEXT_WIDTH:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def fit(draw, text):
    """Groesste Schrift, mit der die Ueberschrift in Breite, Hoehe und Zeilenzahl passt."""
    for size in SIZES:
        font = ImageFont.truetype(webfont("SpaceGrotesk", 700), size)
        lines = wrap(draw, text, font)
        fits = max(draw.textlength(l, font=font) for l in lines) <= TEXT_WIDTH
        if fits and len(lines) <= MAX_LINES and len(lines) * size * LINE_HEIGHT <= TEXT_BOTTOM - TEXT_TOP:
            return font, lines, size * LINE_HEIGHT
    raise SystemExit("Ueberschrift passt nicht ins Vorschaubild: " + text)


def render(background, tag, headline, out):
    img = background.copy()
    draw = ImageDraw.Draw(img)
    logo = Image.open(og.LOGO).convert("RGBA")
    logo = logo.resize((LOGO_WIDTH, int(logo.height * LOGO_WIDTH / logo.width)), Image.LANCZOS)
    img.paste(logo, ((og.W - LOGO_WIDTH) // 2, LOGO_TOP), logo)
    small = ImageFont.truetype(webfont("Manrope", 700), 24)
    draw.text((og.W / 2, TAG_TOP), tag.upper(), font=small, fill=og.CYAN, anchor="ma")
    font, lines, step = fit(draw, headline)
    y = (TEXT_TOP + TEXT_BOTTOM) / 2 - step * (len(lines) - 1) / 2
    for i, line in enumerate(lines):
        draw.text((og.W / 2, y + i * step), line, font=font, fill=og.TEXT_MAIN, anchor="mm")
    draw.text((og.W / 2, 575), "GRUNDKE-IT.DE", font=small, fill=og.TEXT_MUTED, anchor="ma")
    img.save(out, "JPEG", quality=88, optimize=True, progressive=True)


def pages():
    for p in gen.PLACES:
        yield "it-service-" + p["slug"], "IT-Betreuung vor Ort", "IT-Service in " + p["name"]
    for s in gen.SERVICES:
        area = next((a for prefix, a in AREAS if s["slug"].startswith(prefix)), "Für Betriebe im Münchner Osten")
        yield s["slug"], area, plain(s.get("name") or s["h1"])
    for slug, (tag, headline) in HAND.items():
        yield slug, tag, headline


def main():
    bg = og.make_background()
    og.add_radial_glow(bg, og.W * 0.5, og.H * 0.30, 520, og.CYAN, max_alpha=0.28)
    og.add_vertical_stripes(bg)
    background = Image.fromarray(bg)
    for slug, tag, headline in pages():
        out = ROOT / "assets/img/og" / (slug.replace("/", "-") + ".jpg")
        render(background, tag, headline, out)
        print(f"{out.name:42} {out.stat().st_size // 1024:3} KB  {headline}")


if __name__ == "__main__":
    main()
