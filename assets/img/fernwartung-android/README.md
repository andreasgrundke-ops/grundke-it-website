# Bildschirmfotos Android-Fernwartung (/fernwartung/#android)

Echte Bildschirmfotos vom Handy, keine KI-Bilder. Format WebP, Hochformat 9:20 (z. B. 1080 x 2400, im
HTML mit `width="400" height="889"` eingebunden). Persönliche Daten (Benachrichtigungen, Kontakte, echte
ID und Passwort) vorher unkenntlich machen.

Einsetzen: In `fernwartung/index.html` steht in jeder `figure.fw-shot` ein Kommentar mit dem fertigen
`<img>`-Tag samt Alt-Text. Platzhalter `div.fw-shot-ph` durch dieses `<img>` ersetzen. Bild nicht in den
Pre-Cache von `sw.js` aufnehmen.

| Datei | Schritt |
|---|---|
| schritt-01-download.webp | Download-Warnung im Browser |
| schritt-02-unbekannte-apps.webp | „Aus dieser Quelle zulassen“ eingeschaltet |
| schritt-03-play-protect.webp | Play Protect, „Weitere Details“ → „Trotzdem installieren“ |
| schritt-04-berechtigungen.webp | erste Berechtigungsabfrage der App |
| schritt-05-hinweis-version.webp | Hinweis auf neuere RustDesk-Version |
| schritt-06-bildschirm-freigeben.webp | Android-Abfrage „Gesamter Bildschirm“ / „Starten“ |
| schritt-07-beenden.webp | App mit laufendem Dienst, Knopf zum Stoppen |
| schritt-08-wieder-sperren.webp | „Aus dieser Quelle zulassen“ wieder aus |

`qr-fernwartung-android.svg` zeigt auf `https://grundke-it.de/fernwartung/#android` (erzeugt mit segno, 23.11.2026).
