# STATUS – grundke-it.de Website
<!-- CI 2026.01 · Grundke IT-Service · Standard-Statusdatei, wird von Mensch+KI gepflegt -->

**Stand:** 2026-12-30 · **Status:** Live

## Was ist das
grundke-it.de Website – siehe README/CLAUDE.md im Projekt.

## Aktueller Stand
30.12.2026: Release 2.3.19 vorbereitet (Push und Tag offen): Bewegung nur mit CSS (Seitenübergang, ab 1024 px schrumpfende Kopfzeile, ein Abschnittswechsel), alles hinter `prefers-reduced-motion`. Versionen: `CACHE_NAME` `grundke-it-v2.3.19`, `RUNTIME_CACHE` `grundke-it-runtime-v65`, `ASSET_VER` 2026.12.b. Die Stände 2.2.1 bis 2.3.18 stehen in `CLAUDE.md`. `check_seo.py` meldet gegen die alte Vorher-Messung Abweichungen, die schon der Live-Stand 2.3.18 hat (Ausnahmeliste nachziehen). `check_static.py` AK14r und `check_design.py` AK-R1-22 laufen nur neben `_intern/` durch, nicht in einem Worktree an anderer Stelle.

06.11.2026: Release 2.2.0 „Klarheit und Handwerk“ (T1 Mobil: Hover nur mit Maus, Druck-Feedback, `viewport-fit`, Lenis nur Desktop; T2 Startseite: Hero klarer, Slop-Reste raus, Symbolbild, `areaServed`; T3 Versionen, Bildposition Desktop unter dem Zitat, Höhenbasis, Doku). Höhe `#it-betreuung` am Handy 1454 px (Basis vorher 1346 px): bewusst, weil B7 zwei Sätze zu Vertretung und Systemhaus ergänzt. Budgets unverändert (`#schnellcheck` ≤ 4000, `#preise` ≤ 5000, Seite ≤ 12000). Push erst nach Sichtprüfung.

18.10.2026: Release 2.1.2 (Aufräumen: am Handy unter dem Film und im Abschluss nur der WhatsApp-Knopf, die Leiste trägt alle drei Wege; `/kontakt/` ohne Leiste; Preiskarten Starter und Premium mit grünem Kontur-Knopf, Business voll; Überzeilen auf der Startseite nur noch an Stimmen, Schnellcheck und Preisen; Link zum Betreuerwechsel im Hero unter den Knöpfen; Film-Knopf mit sichtbarem Text als Namen; Beispiel-Chat nachts mit passendem Fall zuerst; eigener WhatsApp-Satz für das Menü; Film v2.2 mit „netto zzgl. MwSt.“ beim Preis und dem KI-Hinweis wie am Player); davor 2.1.1 (Hero wieder mit Beispiel-Chat: erste Nachricht statisch, gekennzeichnet, Bühne entfernt; H1 „Dein ITler geht nicht ran? Ich schon.“ mit Schutzsatz, Leitzeile auf Notdienst- und Wechselseite und Vorschaubild unverändert; Ausrichtung auf Firmenkunden in Hero-Zeile, FAQ „Für wen arbeitest du?“, Abschlusszeile, Preis-Hinweis, Schema `audience` und `llms.txt`; Kontaktwege überall in der Reihenfolge WhatsApp, Telefon, E-Mail mit WhatsApp als grüner Hauptaktion, auch in der Navigation; Kasten „Direkt erreichbar“ entfernt; Film „Lieber schauen statt lesen?“ (1:31, `assets/video/`, Fassade, Untertitel, KI-Hinweis am Player, VideoObject); „erster Ansprechpartner“ in „So arbeite ich“; Software als Dienst auf `/software-nach-mass/`); davor 2.1.0 (Hero „Ein Weg“), enthält 2.0.1 (Abschnitt „So arbeite ich“ statt Systemhaus-Vergleich, FAQ-Passungsfrage, KI-Kennzeichnung im Abschluss); davor 2.0.0 (ruhigere Optik, Dock neu, Version im Fuß, Stundensatz-Wortlaut).

- **Versionen:** `sw.js` `CACHE_NAME` `grundke-it-v2.3.19`, `RUNTIME_CACHE` `grundke-it-runtime-v65`, `ASSET_VER` 2026.12.b,
  `SITE_VERSION` 2.3.19 (Fuß „Version x.y.z · Stand TT.MM.JJJJ“ aus dem Generator). `SITE_VERSION` bei jedem
  Release mit dem `CACHE_NAME`-Suffix gleichziehen; `check_static.py` prüft das.
- **Kontaktleiste (Dock):** eine Quelle im Generator (`STICKY`-Marken), nur bis 1279 px sichtbar, ab 1280 px
  ausgeblendet; nie in einzelnen Dateien ändern. Seit 2.1.1 Reihenfolge WhatsApp (Hauptaktion, grüne Fläche),
  Anrufen (getönt mit Kontur), E-Mail.
- **Film (seit 2.1.1):** Abschnitt „Lieber schauen statt lesen?“ auf der Startseite, Dateien unter `assets/video/`
  (Endfassung 1080p und 720p, Untertitel als VTT, Vorschaubild), geladen erst auf Klick (Fassade), KI-Hinweis am
  Player, `VideoObject` im Schema. Video und VTT kommen nie in den Pre-Cache; `sw.js` reicht `.mp4`, `.vtt` und
  Range-Anfragen durch. Neue Prüfungen: `check_static.py` AKF und AKK, `check_design.py` R2-FILM.
- **Zielgruppe:** nur Betriebe (Ein-Personen-Gewerbe bis rund 50 Mitarbeiter). Sichtbar im Abschluss jeder Seite
  (`p.cta-fuer`), an den Preisen der Startseite, in der FAQ „Für wen arbeitest du?“ und als `audience` im Schema.
- **Typo:** `body.is-home` trägt die größere Schriftskala der Startseite; Unterseiten bewusst ohne.
- **Stundensatz:** Wortlaut einheitlich „110 € netto zzgl. MwSt.“ (`HOME_PRICE_LINES` in `check_static.py`).
- **Struktur seit 10.–12.10.2026:** Startseite am Handy rund 10.300 px (Lighthouse 100/100/100/100, LCP 828 ms,
  CLS 0,01). Alle 26 Generator-Seiten in einer Hülle (`render_shell` in `tools/build_landingpages.py`: Kopf,
  Abschnitte im Wechsel, FAQ seitlich, Abschluss `closing()`), Seitenstile in `style.css`, Font-Preload gegen
  Layout-Shift. Schulung, Kontakt, Fernwartung, Rechtsseiten und 404 in der neuen Hülle; `sync_shared()`
  schreibt Abschluss und Font-Preload auch in die Handseiten. Interne Dateien (`tools/`, `*.md`, `Audit 2026-04/`)
  gehen nicht ins Pages-Artefakt (`deploy.yml`).
- **Inhalte:** `/empfehlungen/` mit Einrichtungs-Pauschalen (Richtwerte „ca.“); Hero-Chat zeigt abends und am
  Wochenende 20–40 Minuten bis zur Antwort; Barrierefreiheitserklärung beschreibt Chat, Pause-Knopf und
  Wischleiste. Service Worker cached nur erfolgreiche Antworten und leitet offline auf die Startseite.
- **Prüfwerkzeuge** in `tools/checks/` (Verzeichnis nicht im Deploy, `check_static.py --ci` läuft vor dem
  Upload und stoppt den Deploy bei Fehlern): `check_static.py` (Zusagewörter, Seitendaten, Pre-Cache,
  Rechtstexte gegen Basis-Commit, Versionen), `check_site.py` (Länge ≤ 8.000 px bei 390, erster Bildschirm,
  Überlauf), `check_seo.py` (Parität zu `../_intern/messungen/vorher`, Ausnahmen in
  `../_intern/messungen/seo-ausnahmen.json`), `check_visual.py` (Startseite pixelgleich), neu
  `check_design.py` (`--release r1`, `--heights --baseline`) und `check_sw.py` (`--upgrade`).
  Python 3.13 mit Playwright.

## Verlauf (kurz)
- 18.10.2026: Release 2.1.1: Hero wieder mit Beispiel-Chat (Bühne entfernt), H1 mit Schutzsatz, Ausrichtung auf Firmenkunden, Kontaktreihenfolge WhatsApp, Telefon, E-Mail (WhatsApp grün, auch in der Navigation), Kasten „Direkt erreichbar“ entfernt, Film auf der Startseite, „erster Ansprechpartner“, Software als Dienst auf `/software-nach-mass/`.
- 17.10.2026: Bing/IndexNow: `BingSiteAuth.xml` und IndexNow-Schlüsseldatei liegen live; `tools/indexnow.py` meldet die Sitemap-URLs (31) an IndexNow, erster Ping HTTP 200. Nach jedem Deploy mit neuen oder geänderten Seiten erneut laufen lassen (`python tools/indexnow.py`, nicht Teil des Builds).
- 09.10.2026: Hero nur noch Chat, Fernwartung mit Umschalter Windows/Linux/macOS, TeamViewer raus,
  Website-Preise neu (ca. 800 / 1.300 / 2.000 €, Betrieb optional 40 €/Monat).
- 07.10.2026: Konzept „Sichtbarkeit und Wachstum“: Software, Websites, IT-Betreuer wechseln,
  Lizenzen, E-Rechnung, Digitalbonus, Ratgeber; Preise über `PRICES`/`SHOW_FROM_PRICES`.
- 02./03.10.2026: Chat-Hero statt Slider; SW-Fix (`cache:'reload'` beim Install).
- 23.09.2026: ein Menü und ein Fuß für alle Seiten über den Generator (`sync_shared()`).
- 22.08.2026: KI als zweite Säule (vier KI-Seiten, `llms.txt`).
- 29.08.2026: unverlinktes Arbeitsbuch `/ki-arbeitsplatz-onboarding-kit/` (noindex, nicht im Pre-Cache).
- 01.08.2026: Regel eingeführt – bei jedem Release `CACHE_NAME` und `RUNTIME_CACHE` in `sw.js` erhöhen.
- 27.07.2026: kanonische Domain non-www.

## Nächster Schritt
- KI-Sichtbarkeit (Recherche 17.10.2026, `../_intern/reports/Gelbe Seiten KI Check Vergleich.md`): Lücken liegen off-site. 1) Google-Unternehmensprofil vervollständigen, 2) mehr Bewertungen mit Text, 3) Bing Places + einheitliche NAP in Gelbe Seiten, Das Örtliche, 11880, Apple Business Connect, LinkedIn, 4) Erwähnungen auf Drittseiten (Partner, Referenzen, lokale Presse), 5) eigene Messung: festes Fragenset, mehrere Läufe je KI (ChatGPT, Google AI, Gemini, Copilot, Perplexity), Nennungsanteil vierteljährlich. Prüfmodul dafür im MSP Manager geplant.
- Medien: Motion Graphics und Erklärvideo über `motion-video`/Higgsfield möglich, Credits vorher freigeben lassen (Gehirn-Regel medien-motion-higgsfield-elevenlabs).
- Bing Webmaster Tools (Andreas, im Browser): Seite verifiziert? Sitemap `https://grundke-it.de/sitemap.xml` eingereicht? Startseite per URL-Prüfung testen. Stand im Repo nicht sichtbar.
- Search Console prüfen: um den 24.10. und den 07.11.2026 (zwei und vier Wochen nach dem Umbau).
- Ortsseiten: eigene Fakten und FAQ, sobald die Angaben vorliegen (Entwurf intern).
- Längenbudgets sind fast voll (Stand 18.10.2026 bei 390 px: `#preise` 4.994 von 5.000, software-nach-mass 7.968 von 8.000,
  Startseite 11.392 von 12.000; außerdem `#schnellcheck`, ki-dsgvo, empfehlungen > 96 %): neue Texte dort nur mit Kürzung an anderer Stelle.
- GitHub Actions auf Versionen ohne Node-20-Warnung heben.
- Offen: Linux-Fernwartung auf echtem Mint testen; AGB-PDF von 2024 aktualisieren.

## Blocker
(keine)

---
*Regel: Diese Datei bei jedem Arbeitsblock aktualisieren – sie füttert Mission Control und Jarvis.*
