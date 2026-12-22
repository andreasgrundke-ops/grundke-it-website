# Bildnachweis / Image Credits

**Stand:** 2026-12-22

## Startseite

Seit dem 02.10.2026 nutzt der Hero der Startseite keine Fotos mehr: Das Handy und der
Beispiel-Chat sind in HTML/CSS gezeichnet (`index.html`, `assets/js/hero-chat.js`). Die fünf
Unsplash-Bilder des alten Hero-Sliders (`hero-01` bis `hero-05`, Unsplash License) wurden aus dem
Repo entfernt; sie stehen nur noch in der Git-Historie.

### Symbolbild Arbeitsplatz (seit Release 2.2.0)

| Feld | Wert |
|---|---|
| Dateien | `assets/img/fernwartung-arbeitsplatz-640.{avif,webp,jpg}`, `assets/img/fernwartung-arbeitsplatz-1200.{avif,webp,jpg}` |
| Verwendung | Startseite, ab 768 px in `#it-betreuung` (am Handy nicht eingebunden); sichtbar als „Symbolbild“ gekennzeichnet |
| Quelle | Unsplash, Foto-ID `P_dneF5Pz_c` (früher `hero-01-office.jpg` im Hero-Slider, Git `c3e7408^`) |
| Fotograf | Power Digital Marketing |
| Lizenz | [Unsplash License](https://unsplash.com/license), Prüfdatum 06.11.2026 |
| Bearbeitet | Zuschnitt 16:9 ohne den oberen Teil des Wandposters, Hintergrund weich unscharf wie geringe Schärfentiefe (Poster, Aushänge, Aufkleber, Wandbild unlesbar), Person, Monitor und Laptop scharf; Metadaten (EXIF/XMP) entfernt; verkleinert auf 640 und 1200 px |

Das Bild zeigt nicht Andreas Grundke. Es wird nicht als `Person.image` verwendet, und kein Text auf der
Seite behauptet etwas anderes.

## Logo (Wortmarke) seit Release 2.3.15

Wortmarke „grundke IT-Service“ mit Eckklammern, 22.12.2026 geometrisch neu aufgebaut nach Maß und Form des
bisherigen Logos (eigene Marke, keine Fremdschrift). Quelle `assets/img/logo-grundke-it.svg`, alle Fassungen
erzeugt `tools/build_logos.py`; die bisherigen Pixel-Dateien sind daraus neu gerendert.

## Icon (Favicon, Apple, Android) seit Release 2.3.14, Fassung 2.3.16

Weißes „IT“ auf Markenblau `#0c4da2`, ohne Sprechblase (seit 2.3.16; 2.3.14 hatte eine weiße
Sprechblase auf Cyan, im Browser-Reiter zu schwach). Selbst gezeichnet (SVG),
keine Fremdquelle. Quelle `assets/img/icon-grundke-it.svg`, alle Größen erzeugt
`tools/build_icons.py` (Favicon 16/32/48, Apple 180, Android 192/512, eigene maskable-Fassung
mit Schutzrand). Das vorherige Headset-Icon hatte keinen Herkunftsnachweis und ist ersetzt.

## Offen

- [ ] Porträtfotos von Andreas Grundke (Shooting geplant: Porträt, am Netzwerkschrank, am Laptop,
      mit Telefon) – danach Avatar im Hero-Chat und „Über mich" damit bestücken und hier eintragen.

## Unsplash-Lizenz (für künftige Fremdbilder)

Unsplash-Bilder sind unter der [Unsplash License](https://unsplash.com/license) frei nutzbar,
auch kommerziell, ohne Namensnennung (Namensnennung ist aber empfohlen).
Hotlinking direkt von Unsplash-Servern ist NICHT erlaubt – Bilder liegen daher lokal.
