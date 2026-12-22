#!/usr/bin/env python3
# ====================================================================
# Titel:        tools/build_icons.py
# Version:      1.1.0
# Autor:        Andreas Grundke / Grundke IT-Service
# Datum:        2026-12-22
# Beschreibung: Erzeugt Favicon, Apple- und Android-Icons der Website aus
#               EINER Quelle: assets/img/icon-grundke-it.svg (weisses
#               "IT" auf Markenblau #0c4da2, seit 1.1.0; vorher Sprechblase
#               auf Cyan; Markenpruefung M2).
#               Ablauf: 1. SVG lesen
#                       2. je Ziel eine Fassung bauen: "any" (abgerundete
#                          Kachel, Ecken transparent), "apple" (volles
#                          Quadrat, iOS rundet selbst), "maskable" (volle
#                          Flaeche, Motiv auf 76 % verkleinert, damit der
#                          runde Android-Zuschnitt nichts abschneidet)
#                       3. mit Chrome (Playwright) in exakter Pixelgroesse
#                          rendern, favicon.ico aus 16/32/48 zusammensetzen
#               Aufruf aus dem Repo-Wurzelordner mit Python 3.13:
#               <Python313>\python.exe tools/build_icons.py
#               Danach: CACHE_NAME/RUNTIME_CACHE in sw.js erhoehen.
# Aenderungen:  1.0.0  2026-12-22  Grundke  erste Fassung (Release 2.3.14)
#               1.1.0  2026-12-22  Grundke  Kachel Markenblau, IT ohne Sprechblase (Release 2.3.16)
# ====================================================================
"""Website-Icons aus assets/img/icon-grundke-it.svg erzeugen."""
import io
import os
import re
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

WURZEL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
QUELLE = os.path.join(WURZEL, 'assets', 'img', 'icon-grundke-it.svg')
KACHEL_FARBE = '#0c4da2'
MASKABLE_ANTEIL = 0.76   # Motiv innerhalb der sicheren Zone (Kreis 80 %)

# Ziel -> (Pixel, Fassung)
ZIELE = {
    'favicon-16x16.png': (16, 'any'),
    'favicon-32x32.png': (32, 'any'),
    'android-chrome-192x192.png': (192, 'any'),
    'android-chrome-512x512.png': (512, 'any'),
    'android-chrome-maskable-192x192.png': (192, 'maskable'),
    'android-chrome-maskable-512x512.png': (512, 'maskable'),
    'apple-touch-icon.png': (180, 'apple'),
}
ICO_GROESSEN = (16, 32, 48)


def fassung(svg, art):
    """SVG fuer die Fassung umbauen; die Quelle traegt die Kachel als erstes <rect>."""
    treffer = re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S)
    if treffer is None:
        raise ValueError(f'{QUELLE}: kein <svg>-Element gefunden')
    innen = treffer.group(1)
    motiv = re.sub(r'^\s*<rect[^>]*/>', '', innen, count=1)
    if art == 'any':
        return svg
    flaeche = f'<rect width="512" height="512" fill="{KACHEL_FARBE}"/>'
    if art == 'apple':
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{flaeche}{motiv}</svg>'
    k = MASKABLE_ANTEIL
    v = 256 * (1 - k)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{flaeche}'
            f'<g transform="translate({v:.2f} {v:.2f}) scale({k})">{motiv}</g></svg>')


def rendern(seite, svg, px):
    """SVG in exakter Groesse mit transparentem Hintergrund als PNG-Bytes."""
    seite.set_viewport_size({'width': px, 'height': px})
    seite.set_content(
        '<html><body style="margin:0;background:transparent">'
        + svg.replace('<svg ', f'<svg width="{px}" height="{px}" style="display:block" ', 1)
        + '</body></html>')
    return seite.screenshot(omit_background=True, clip={'x': 0, 'y': 0, 'width': px, 'height': px})


def main():
    with open(QUELLE, encoding='utf-8') as f:
        svg = f.read()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome')
        seite = browser.new_page(device_scale_factor=1)
        for name, (px, art) in ZIELE.items():
            daten = rendern(seite, fassung(svg, art), px)
            if art == 'apple':   # iOS: keine Transparenz
                bild = Image.open(io.BytesIO(daten)).convert('RGB')
                puffer = io.BytesIO()
                bild.save(puffer, 'PNG', optimize=True)
                daten = puffer.getvalue()
            with open(os.path.join(WURZEL, name), 'wb') as f:
                f.write(daten)
            print(f'{name:40s} {px:4d} px  {art}')
        ico = [Image.open(io.BytesIO(rendern(seite, svg, g))).convert('RGBA') for g in ICO_GROESSEN]
        browser.close()
    ico[-1].save(os.path.join(WURZEL, 'favicon.ico'), format='ICO',
                 sizes=[(g, g) for g in ICO_GROESSEN], append_images=ico[:-1])
    print('favicon.ico', ICO_GROESSEN)
    return 0


if __name__ == '__main__':
    sys.exit(main())
