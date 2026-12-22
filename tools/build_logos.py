#!/usr/bin/env python3
# ====================================================================
# Titel:        tools/build_logos.py
# Version:      1.0.0
# Autor:        Andreas Grundke / Grundke IT-Service
# Datum:        2026-12-22
# Beschreibung: Erzeugt alle Logo-Dateien der Website aus EINER Quelle:
#               assets/img/logo-grundke-it.svg (Wortmarke, geometrisch neu
#               aufgebaut 22.12.2026, Markenpruefung M1).
#               Ablauf: 1. Quelle lesen, Farbe am <path> ersetzen
#                          (Blau #0c4da2, Weiss, Schwarz)
#                       2. Vektor-Fassungen logo-grundke-it-white.svg und
#                          -black.svg schreiben
#                       3. Raster mit Chrome (Playwright) rendern, Namen und
#                          Groessen wie bisher, damit alte Verweise (Mail,
#                          Schema, Vorschaubilder) weiter stimmen
#                       4. Badge (weisse Marke auf blauer Kachel) neu setzen
#               Aufruf aus dem Repo-Wurzelordner mit Python 3.13:
#               <Python313>\python.exe tools/build_logos.py
#               Danach: tools/build_og_images.py (Vorschaubilder nutzen das
#               weisse Logo) und CACHE_NAME/RUNTIME_CACHE in sw.js erhoehen.
# Aenderungen:  1.0.0  2026-12-22  Grundke  erste Fassung (Release 2.3.15)
# ====================================================================
"""Logo-Dateien aus assets/img/logo-grundke-it.svg erzeugen."""
import io
import os
import re
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

WURZEL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
IMG = os.path.join(WURZEL, 'assets', 'img')
QUELLE = os.path.join(IMG, 'logo-grundke-it.svg')
BLAU, WEISS, SCHWARZ = '#0c4da2', '#ffffff', '#111111'

# Vektor-Fassungen: Name -> Farbe
VEKTOR = {'logo-grundke-it-white.svg': WEISS, 'logo-grundke-it-black.svg': SCHWARZ}

# Raster: Name -> (Breite, Hoehe, Farbe, Hintergrund oder None fuer transparent)
RASTER = {
    'logo-grundke-it.png': (1200, 400, BLAU, None),
    'logo-grundke-it-white.png': (1200, 400, WEISS, None),
    'logo-grundke-it-white-480.png': (480, 160, WEISS, None),
    'logo-grundke-it-white-480.webp': (480, 160, WEISS, None),
    'logo-grundke-it.jpg': (300, 100, BLAU, '#ffffff'),
    'logo-grundke-it.gif': (948, 316, BLAU, None),
}

# Badge: weisse Marke 1:1 auf blauer Kachel 1380 x 520, Ecken rund (wie bisher)
BADGE = ('logo-grundke-it-badge.png', 1380, 520, 90, 60, 40)
BADGE_KLEIN = ('logo-grundke-it-badge-112.webp', 112)


def faerben(svg, farbe):
    neu, anzahl = re.subn(r'(<path[^>]*\bfill=")[^"]+(")', rf'\g<1>{farbe}\g<2>', svg, count=1)
    if anzahl != 1:
        raise ValueError(f'{QUELLE}: kein <path fill="..."> gefunden')
    return neu


def rendern(seite, inhalt, breite, hoehe):
    """HTML-Schnipsel in exakter Pixelgroesse mit transparentem Hintergrund rendern."""
    seite.set_viewport_size({'width': breite, 'height': hoehe})
    seite.set_content('<html><body style="margin:0;background:transparent">' + inhalt + '</body></html>')
    daten = seite.screenshot(omit_background=True, clip={'x': 0, 'y': 0, 'width': breite, 'height': hoehe})
    return Image.open(io.BytesIO(daten)).convert('RGBA')


def svg_block(svg, breite, hoehe):
    return svg.replace('<svg ', f'<svg width="{breite}" height="{hoehe}" style="display:block" ', 1)


def speichern(bild, name, hintergrund=None):
    ziel = os.path.join(IMG, name)
    endung = name.rsplit('.', 1)[1]
    if hintergrund:
        flaeche = Image.new('RGBA', bild.size, hintergrund)
        flaeche.alpha_composite(bild)
        bild = flaeche
    if endung == 'jpg':
        bild.convert('RGB').save(ziel, 'JPEG', quality=92, optimize=True)
    elif endung == 'gif':
        _gif(bild, ziel)
    elif endung == 'webp':
        bild.save(ziel, 'WEBP', quality=90, method=6)
    else:
        bild.save(ziel, 'PNG', optimize=True)
    print(f'{name:36s} {bild.size[0]:5d} x {bild.size[1]:<4d}')


def _gif(bild, ziel):
    """GIF kennt nur volle Transparenz: Kanten gegen Weiss glaetten, Rest transparent."""
    alpha = bild.getchannel('A')
    weiss = Image.new('RGBA', bild.size, '#ffffff')
    weiss.alpha_composite(bild)
    pal = weiss.convert('RGB').quantize(colors=255)
    pal.paste(255, mask=alpha.point(lambda a: 255 if a < 8 else 0))
    pal.save(ziel, 'GIF', transparency=255, optimize=True)


def main():
    with open(QUELLE, encoding='utf-8') as f:
        quelle = f.read()
    for name, farbe in VEKTOR.items():
        with open(os.path.join(IMG, name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(faerben(quelle, farbe))
        print(f'{name:36s} Vektor {farbe}')
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome')
        seite = browser.new_page(device_scale_factor=1)
        for name, (b, h, farbe, grund) in RASTER.items():
            speichern(rendern(seite, svg_block(faerben(quelle, farbe), b, h), b, h), name, grund)
        name, b, h, x, y, r = BADGE
        kachel = (f'<div style="position:relative;width:{b}px;height:{h}px;background:{BLAU};border-radius:{r}px">'
                  f'<div style="position:absolute;left:{x}px;top:{y}px">'
                  f'{svg_block(faerben(quelle, WEISS), 1200, 400)}</div></div>')
        badge = rendern(seite, kachel, b, h)
        speichern(badge, name)
        browser.close()
    klein_name, px = BADGE_KLEIN
    klein = Image.new('RGBA', (px, px), (0, 0, 0, 0))
    hoehe = round(badge.height * px / badge.width)
    klein.alpha_composite(badge.resize((px, hoehe), Image.Resampling.LANCZOS), (0, (px - hoehe) // 2))
    speichern(klein, klein_name)
    return 0


if __name__ == '__main__':
    sys.exit(main())
