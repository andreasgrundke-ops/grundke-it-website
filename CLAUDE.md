# CLAUDE.md — Grundke-IT-Website

> Teil des Workspace `00_KI_Work` · Strang **02_GIT** · Router + globaler Kontext: Root-Master `00_KI_Work\CLAUDE.md` (§0 Projekt-Router).

## Zweck
Eigene Firmen-Website Grundke IT-Service, live unter https://grundke-it.de.
Zwei Saeulen: klassische IT-Betreuung fuer KMU im Raum Muenchen Ost und (seit 08/2026)
KI-Anwendungen fuer den Betrieb.

## Stack / Technik
- Statisches HTML, Vanilla CSS + JS, kein Framework. Dark Mode, PWA-faehig.
- **Hosting seit 08.11.2026: eigener Hetzner-VPS** (nginx-Container `grundke-it-web` hinter dem zentralen Caddy,
  Security-Header inkl. CSP aus Caddy). Deploy durch `git push origin main`: die Action prueft und baut, schreibt das
  bereinigte Artefakt in Branch `live`; ein Cron auf dem VPS holt `live` jede Minute und schaltet atomar um (3 Staende
  bleiben, Rollback `rollback.sh --vorher`). GitHub Pages ist seit 08.11.2026 abgeschaltet.
  Startseite `Cache-Control: max-age=600`, `sw.js` `no-cache`. Betrieb, Rueckbau: `../_intern/vps/grundke-it-web/INSTALL.md`.
  Live pruefen mit `tools/checks/check_headers.py` und `check_csp.py --base https://grundke-it.de`.
- **Sicherung, zwei Quellen:** GitHub (alle Branches pushen, auch Zwischenstände als `wip/…`) und Wasabi
  (`backup-to-wasabi.yml`: sonntags 03:17 UTC, bei jedem Tag `v*`, manuell). **Bei jedem Release `git tag vX.Y.Z`
  und pushen**, das löst die Release-Sicherung unter `releases/` aus. Bis 14.12.2026 lief der Workflow nur bei Tags
  und von Hand, deshalb gab es seit 08.11.2026 keine Sicherung.
- **Kanonische Domain: non-www** (`https://grundke-it.de`). Neue URLs immer non-www schreiben.
- `assets/css/style.css` ist gemeinsam, seitenspezifische Styles liegen inline im `<style>`-Block.

### Die zwei Dinge, die man vorher wissen muss
1. **`tools/build_landingpages.py` ist die Single Source of Truth** fuer alle Orts-, Leistungs-
   und KI-Seiten sowie die Angebots- und Ratgeberseiten (aktuell 27 Stueck, seit 10.10.2026 inkl. Schulung) und fuer `sitemap.xml`. Diese `index.html`-Dateien
   niemals von Hand aendern, sondern die Datenlisten `PLACES`/`SERVICES` pflegen und
   `python tools/build_landingpages.py` laufen lassen. Handgebaut sind nur: Startseite,
   kontakt, fernwartung, empfehlungen, tree, ki-arbeitsplatz-onboarding-kit,
   404 und die Rechtsseiten.
   **Navigation und Footer (`<header class="site-header">`, `<footer class="site-footer">`)
   kommen seit 23.09.2026 fuer ALLE Seiten aus dem Generator** (`NAV_ITEMS`/`nav_html`,
   `footer_html`); `sync_shared()` schreibt beides auch in die Startseite und die handgebauten
   Seiten (`HAND_PAGES`). Nie in einer einzelnen Datei aendern — bis dahin gab es vier
   Menue- und fuenf Footer-Varianten.
2. **Bei JEDEM Release `CACHE_NAME` und `RUNTIME_CACHE` in `sw.js` erhoehen.** Statische
   Dateien laufen Cache-First; ohne Erhoehung sieht ein wiederkehrender Besucher weiter die
   alte Version, obwohl der Deploy durch ist. Das ist hier schon zweimal passiert.

### Unverlinkte Seiten
`/tree/`, `/ki-arbeitsplatz-onboarding-kit/` sind **bewusst nicht verlinkt**. `/schulung/` ist seit 20.12.2026 abends wieder gelistet, aber ohne Verkauf: „in Erprobung“, Preis auf Anfrage, Anfrage unverbindlich (FernUSG-Klärung offen). Ausblenden ginge über `"unlisted": True` im SERVICES-Eintrag: kein Eintrag in
Navigation, Footer oder `sitemap.xml`, `<meta name="robots" content="noindex, nofollow">` im Kopf und
`Disallow` in `robots.txt` fuer alle Crawler einschliesslich der KI-Bots. Wer den Link hat, kommt
ohne Zugangsdaten hinein — das ist so gewollt, ist aber **kein Zugriffsschutz**. Das Repo ist public,
die Dateien sind also auch ueber github.com sichtbar. Deshalb dort nur Material, das oeffentlich
unbedenklich ist: keine Kundennamen, keine Projektdaten, keine internen Notizen.

`/ki-arbeitsplatz-onboarding-kit/` ist das Arbeitsbuch zum Onboarding neuer Claude-Nutzer
(vierzehn Phasen, abhakbar, Fortschritt im localStorage des Besuchers). Downloads liegen unter
`ki-arbeitsplatz-onboarding-kit/dateien/`. Die URL bleibt **ohne Versionsnummer** stabil; die
Version steht nur in der Fusszeile, damit sich der Link jederzeit weitergeben laesst und Aenderungen
ohne neue URL moeglich sind. Nicht in den Pre-Cache von `sw.js` aufnehmen.

Weitere Konventionen: FAQ-Texte stehen doppelt (sichtbar und im FAQPage-JSON-LD) und muessen
zeichengleich bleiben; dasselbe gilt fuer die Kundenstimmen und ihre `reviewBody`-Eintraege im
LocalBusiness-Schema. Bewertungen werden **wortgetreu** zitiert — nicht kuerzen, nicht glaetten,
und die Quelle unter der Karte muss stimmen (`Google-Bewertung` nur, wenn sie dort wirklich steht). `dateModified` nur hochsetzen, wenn sich der Inhalt der Seite wirklich
geaendert hat, nicht wegen eines neuen Footer-Links.

## Stand / offen / naechster Schritt
- **Release 2.0.0:** ruhigere Optik, Dock neu, Version im Fuss, Stundensatz-Wortlaut. Umbau "Ein Stil, der Kuemmerer, Handy zuerst":
  Startseite am Handy rund 10.300 px, alle Generator-Seiten in der Huelle `render_shell` (Kopf, Abschnitte im Wechsel,
  Abschluss `closing()`), Schulung/Kontakt/Fernwartung/Rechtsseiten/404 in der neuen Huelle, Empfehlungen mit
  Einrichtungs-Pauschalen, Barrierefreiheitserklaerung neu.
- **Release 2.0.1 (in 2.1.0 enthalten):** im Abschnitt IT-Betreuung „So arbeite ich“ (`ul.itb-how`, sechs Punkte)
  statt Systemhaus-Vergleich, FAQ-Passungsfrage, KI-Kennzeichnung `p.cta-ki` im Abschluss (`closing()`, Startseite von Hand).
- **Startseite Hero „Der Chat“** (H1 „Dein ITler geht nicht ran? Ich schon.“ mit Schutzsatz, seit 2.1.1 wieder mit dem Chat-Handy,
  Bühne entfernt; Leitzeile auf Notdienst- und Wechselseite und Vorschaubild unverändert): Kopf links mit
  Unterzeile, Schutzsatz, Firmenkunden-Zeile, zwei Belegen und Knöpfen; rechts bzw. darunter das Chat-Handy
  (`[data-hero-chat]`, `assets/js/hero-chat.js`). Die erste Kundennachricht steht im HTML, das Skript läuft von dort weiter;
  sichtbare Kennzeichnung „Beispiel-Chat, …“ und Pause-Knopf am Chat, bei reduzierter Bewegung ein fertiger Chat, abends
  20-40 Min. bis zur Antwort. Im Hero unter den Knöpfen (seit 2.1.2) der Link zu /it-betreuer-wechseln/. Abschnitt IT-Betreuung wieder
  „Typische Anrufe“ (`dl.itb-list`). „So arbeite ich“ nennt dich als ersten Ansprechpartner; `/software-nach-mass/` führt
  Software als Dienst (SaaS) für Ein-Personen-Betriebe bis KMU.
- **Kontaktwege (seit 2.1.1):** überall WhatsApp, Telefon, E-Mail in dieser Reihenfolge. WhatsApp ist die Hauptaktion
  (grün `--wa`), Telefon getönt mit Kontur (`--tel-*`), E-Mail neutral; Kopfzeile mit `.nav-wa` und `.nav-tel`
  (unter 1280 px nur das Telefon-Symbol). Den Kasten „Direkt erreichbar“ nach dem Hero gibt es nicht mehr.
  `check_static.py` AKK prüft die Reihenfolge, `check_design.py` AK-R1-03 Farben, Höhen und die Kopfzeile.
- **Release 2.1.2 (Aufräumen):** am Handy über der Leiste nur WhatsApp (Film, Abschluss), `/kontakt/` ohne Leiste
  (`NO_DOCK`), Kontur-Knöpfe Starter/Premium, WhatsApp-Satz `navigation` für das Menü; neue Prüfungen `212-F*` in
  `check_design.py`. Film seit 2.1.2 in Fassung v2.2.
- **Release 2.1.3 (19.10.2026):** /fernwartung/ mit Abschnitt „Fernwartung wieder entfernen“ (Download `msp.grundke-it.de/dist/grundke-fernwartung-entfernen.cmd`, Quelle git-platform/scripts).
- **Release 2.2.0 (06.11.2026, Klarheit und Handwerk):** Hero klarer, Slop-Reste raus, Hover nur mit Maus, Druck-Feedback,
  Lenis nur am Desktop, im Abschnitt IT-Betreuung zwei Sätze zu Vertretung und Systemhaus (`p.itb-grenze`). Das Symbolbild
  (`figure.sym-bild`, Beschriftung „Symbolbild“) steht ab 1024 px rechts direkt unter dem Zitat, unter 768 px gar nicht;
  es zeigt niemanden aus dem Betrieb und darf nie als `Person.image` ins Schema.
- **Release 2.2.1 (07.11.2026):** 9 Google-Bewertungen (`REVIEW_COUNT_GOOGLE`, `llms.txt`), alle wortgetreu auf der Startseite;
  lange Stimmen nur in der Wischleiste, nie als großes Zitat (#preise-Budget). /kontakt/ am Handy flache Karten (68 px).
  Anrede: ich; du für die Person, ihr/euch für den Betrieb.
- **Release 2.2.2 (08.11.2026):** /it-notdienst/ zeigt Frank Geyer („Sofort erreichbar“) statt Polednik; auf der Startseite als großes Zitat zu lang (#preise 5.069 > 5.000).
- **Release 2.3.0 (08.11.2026, Vorbereitung CSP):** keine ausführbaren Inline-Skripte mehr (`assets/js/fernwartung-head.js`,
  `tree/tree.js`, `ki-arbeitsplatz-onboarding-kit/arbeitsbuch.js`; die beiden letzten nicht im Pre-Cache), neue Prüfung AKCSP
  in `check_static.py` (auch kein `on…=`, kein `javascript:`). `fonts.css` steht als `<style id="fonts-css">` im Kopf jeder
  Seite (Generator `FONTS_STYLE`, Quelle bleibt `assets/css/fonts.css`), nicht mehr im Pre-Cache.
- **Release 2.3.1 (08.11.2026): Hosting Hetzner, DSE §3/§5, Impressum** (live mit dem DNS-Wechsel, Spec `_intern/specs/2026-11-08-hosting-vps-security-header-design.md`).
- **Release 2.3.2 (08.11.2026):** robots.txt mit eigenen Gruppen fuer `Claude-SearchBot` und `Applebot`; kein `<img>` mehr
  in CSS-Kommentaren (der Deep Check zaehlte das als Bild ohne Alt-Text).
- **Release 2.3.3 (13.11.2026):** `/schulung/`: Online-Portal und Kombi-Paket stehen auf „Pilotphase“ ohne Preis
  (Andreas 13.11.2026), kein Offer fuer das Portal im Course-Schema, Rechenbeispiel entfernt; Preis erst nach der Pilotphase.
  `price_card` erlaubt Karten ohne Betrag.
- **Release 2.3.4 (17.11.2026):** /empfehlungen/ mit Karte Dell 16 (Anker `#notebook`, Partnerlink mit Tag), toter Kurzlink
  zum USB-Kabel durch Direktlink ersetzt, Produkttexte gekuerzt (Laengenbudget 390 px bei 7.858 von 8.000). Amazon-Empfehlungen
  fuer Kunden kommen immer zuerst hierher, die Mail verlinkt nur die Seite (Gehirn-Regel amazon-partnerlinks-ueber-empfehlungsseite).
- **Release 2.3.5 (07.12.2026):** `/ki-arbeitsplatz-onboarding-kit/` Arbeitsbuch 2.0.0 (vierzehn Phasen, Windows und
  Desktop-App zuerst, Kontextfenster, Modellwahl, Skills, Konnektoren; Speicherschluessel `onb_v2_`). Der Zweig
  `feat/fernwartung-android` trug dieselbe Nummer und bekommt beim Ausrollen 2.3.7.
- **Release 2.3.6 (15.12.2026, Tag `v2.3.6`):** 10 Google-Bewertungen (neu Doris Schneider), `/schulung/` mit Themen
  nach dem SecureLearn-Kurs IT-Sicherheit und Datenschutz, Block „Bald: Schulung KI-Kompetenz“ mit Vormerken per Mail
  (`MAILTO_SCHULUNG["ki"]`), Preise auf Anfrage; Wasabi-Sicherung zusaetzlich sonntags.
  Generator liest die Kontaktadresse seit 15.12.2026 aus der Umgebungsvariable `GRUNDKE_SITE_EMAIL` (einmalig per
  `setx` gesetzt, fehlt sie, bricht der Build ab). Steht die Adresse wieder fest in der Datei, sperrt das
  Datenschutz-Plugin den Build fuer Claude.
- **Release 2.3.11 (21.12.2026, Tag `v2.3.11`):** eigenes Vorschaubild je Seite (`og:image`, `assets/img/og/<slug>.jpg`).
  Neue Seite oder geaenderte H1: `tools/build_og_images.py` laufen lassen, danach den Generator. Hauptmenue passt wieder
  ab 1024 px (`--nav-gap` in `style.css`); neuer Menuepunkt heisst dort nachmessen (`check_design.py` AK-R1-03).
- **Release 2.3.12 (22.12.2026, Tag `v2.3.12`):** `/datenschutz/` §1 und §5 mit der Zählung der Seitenaufrufe ohne IP
  (Caddy-Protokoll ohne IP und Browserkennung, Tagessummen in Mission Control; Betrieb `../_intern/vps/grundke-it-web/statistik/`).
- **Release 2.3.13 (22.12.2026, Tag `v2.3.13`):** `/datenschutz/` gegen die tatsächlichen Dienste abgeglichen (Fehlerprotokoll,
  Microsoft 365 für Mail, Drittstaaten, Wasabi-Sicherung Frankfurt, localStorage); Befunde `../_intern/2026-12-22-dse-abgleich-dienste.md`.
- **Release 2.3.14 (22.12.2026, Tag `v2.3.14`):** neues Icon für Tab und Handy: Sprechblase mit „IT“, weiße Blase auf Cyan (seit 2.3.16 ersetzt, siehe unten)
  (Markenprüfung `../_intern/2026-12-22-marke-pruefung.md`, M2). Quelle `assets/img/icon-grundke-it.svg`; Änderung am Icon
  heißt `python tools/build_icons.py`, danach Cache-Namen in `sw.js` erhöhen. Android hat eigene maskable-Dateien.
- **Release 2.3.15 (22.12.2026, Tag `v2.3.15`):** Wortmarke als Vektor neu aufgebaut (Geraden und Kreisbögen, Ober- und
  Unterkanten durchgehend, d und k oben gleich hoch, „IT-Service“ mit festen Strichstärken). Quelle `assets/img/logo-grundke-it.svg`;
  Änderung heißt `python tools/build_logos.py` (SVG weiß/schwarz, alle PNG/WebP/JPG/GIF, Badge, gleiche Namen und Größen),
  danach `tools/build_og_images.py`, Cache-Namen in `sw.js` erhöhen. Bauskript der Formen: `../_intern/marke/`.
- **Release 2.3.16 (22.12.2026, Tag `v2.3.16`):** `/tree/` neu: blaues Band mit Logo (ohne Kreis), Cyan-Streifen links und
  rechts, WhatsApp als großer Hauptknopf, darunter vier Kacheln in Kanalfarben (Anrufen Blau, E-Mail Orange, Kontakt speichern
  Cyan, Website mit IT-Icon), Kasten „Zufrieden mit meiner Arbeit?“ (Empfehlen grün, Bewerten Google-weiß), Fuß nur Rechtliches.
  Am Handy hochkant passt die Seite ohne Scrollen (Höhen mit `dvh`, geprüft 360×740 bis 430×932 und 375×667; unter 760 px Höhe
  Kacheln quer). Keine Zeitzusage, keine Dauer-Animation; eigene Ansichten für Handy quer (zwei Spalten), Tablet und Rechner
  (Karte mit QR-Code). Drehen lässt sich im Browser nicht sperren, deshalb die Queransicht. Icon jetzt weißes IT auf Markenblau (ohne Sprechblase, im Reiter
  lesbarer). Signatur-Logo `assets/img/signatur/logo-badge.png` aus der neuen Wortmarke.
- **Release 2.3.17 (22.12.2026, Tag `v2.3.17`):** Mail-Signatur kompakt (ohne Logo, mit QR-Code auf /tree/ und anklickbaren
  Kanälen); Bilder `assets/img/signatur/qr-tree.png` (Markenblau) und `sig-wa/tel/mail/web.png` (32 px, angezeigt 16 px).
  Diese Dateien nie umbenennen: verschickte Mails verweisen darauf. Quelle der Signatur `../email-signatur/`.
- **Release 2.3.18 (22.12.2026, Tag `v2.3.18`, Markenprüfung M6/M7):** Icon-Striche überall 1,75 (Ausnahme Haken
  `ico-check` 2,5 und der Beispiel-Chat), Vorschaubilder in Space Grotesk 700 und Manrope 700, geschnitten aus den
  lokalen Webschriften (`tools/build_og_images.py` 1.1.0, braucht fontTools). Markenregeln: `../_intern/marke/MARKE.md`.
- **Release 2.3.19 (30.12.2026, Tag `v2.3.19` beim Ausrollen), Bewegung nur mit CSS** (Ende von `style.css`, alles hinter
  `prefers-reduced-motion: no-preference`): Seitenübergang per View Transitions (Kopfzeile und Kontaktleiste bleiben
  stehen), ab 1024 px schrumpft die Kopfzeile beim Scrollen (nur `transform`), der helle Abschnitt `.sec--light` legt sich
  als Blatt ein. Browser ohne Unterstützung zeigen die Seite wie bisher.
- **Versionen jetzt (Release 2.3.19):** `sw.js` `CACHE_NAME` `grundke-it-v2.3.19`, `RUNTIME_CACHE` `grundke-it-runtime-v65`,
  `ASSET_VER` 2026.12.b, `SITE_VERSION` 2.3.19 (Fuss "Version x.y.z · Stand TT.MM.JJJJ" aus dem Generator).
  `SITE_VERSION` bei jedem Release mit dem `CACHE_NAME`-Suffix gleichziehen, `check_static.py` prueft das.
  `check_static.py --ci` laeuft im Deploy und stoppt ihn bei Fehlern.
- **Kontaktleiste (Dock):** kommt aus einer Quelle im Generator (`STICKY`-Marken), nur bis 1279 px sichtbar,
  ab 1280 px ausgeblendet; nie in einzelnen Dateien aendern. Reihenfolge WhatsApp (Hauptaktion), Anrufen, E-Mail.
- **Film auf der Startseite (seit 2.1.1):** Abschnitt „Lieber schauen statt lesen?“ als Fassade (Vorschaubild, Player erst
  auf Klick), Untertitel, KI-Hinweis am Player, `VideoObject`. Dateien unter `assets/video/`. `sw.js` reicht `.mp4`, `.vtt` und
  Range-Anfragen durch. Prüfungen: `check_static.py` AKF und AKK, `check_design.py` R2-FILM.
  **Filmdateien unter assets/video/ nicht in den Pre-Cache; neue Fassung ersetzt die alte (nur Endfassung im Repo).**
- **Zielgruppe nur Betriebe:** Zeile `p.cta-fuer` in `closing()`, Hinweis an den Preisen der Startseite, FAQ
  „Für wen arbeitest du?“ (Notdienst), `audience` (BusinessAudience) im Unternehmensknoten. Positiv formulieren.
- **Typo:** `body.is-home` traegt die groessere Schriftskala der Startseite; Unterseiten bewusst ohne.
- **Stundensatz:** Wortlaut einheitlich „110 € netto zzgl. MwSt.“ (`HOME_PRICE_LINES` in `check_static.py`).
- **Pruefen vor jedem Release:** `tools/checks/` (check_static, check_site, check_seo mit
  `--allow ../_intern/messungen/seo-ausnahmen.json`, check_visual, `check_design.py` mit `--release r1`
  und `--heights --baseline`, `check_sw.py` mit `--upgrade`), Python 3.13 mit Playwright.
  check_static vergleicht die Rechtstexte je Seite mit ihrem Basis-Commit (`LEGAL_BASE_COMMITS`);
  Rechtstext nur mit Andreas' OK aendern und dann Basis-Commit und `legal_hash.json` nachziehen.
- **Datenschutzerklaerung mitziehen (seit 15.12.2026):** Jede Neuerung, die einen Dienst einbindet oder wechselt
  (Hoster, CDN/Proxy, Mail, Formular, Schriften, Video, Zaehlung, Chat, externe Skripte), bekommt im selben Release
  den passenden Absatz in `/datenschutz/` (Anbieter, Zweck, Sitz, Drittland und Grundlage). Vor jedem Release
  einmal abgleichen: was laedt die Seite wirklich, was nennt die Erklaerung. Register Nr. 25.
- **Offen:** Ortsseiten-Fakten (Entwurf in `../_intern/o5-ortsfakten.md`), Linux-Fernwartung auf echtem
  Mint testen, Search Console um den 24.10. und 07.11.2026, Laengenbudgets fast voll (bei 390 px: `#preise` 4.994 von 5.000, software-nach-mass 7.968 von 8.000, Startseite 11.392 von 12.000; siehe STATUS).
- Details in `STATUS.md`; Spec, Plan, Textblatt, Messungen und Fachwissen ausserhalb des Repos in
  `../_intern/` (Repo ist oeffentlich).

*CI 2026.01 · Grundke IT-Service · www.grundke-it.de*
