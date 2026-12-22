/*
 * Grundke IT-Service · /tree/ · Kontakt speichern (vCard) und Service-Worker-Anmeldung
 * Seit 08.11.2026 (Release 2.3.0) eigene Datei statt Inline-Skript (CSP script-src 'self').
 * 2.3.16 (22.12.2026): Knopf statt Link, Rueckmeldung im Statusfeld, Blob-Adresse erst nach
 * dem Download freigeben (Safari/Firefox brachen sonst still ab), doppelte Telefonnummer raus.
 * Bewusst nicht im Pre-Cache von sw.js (Seite ist unverlinkt).
 */
(function () {
  'use strict';
  var knopf = document.getElementById('vcardBtn');
  var status = document.getElementById('vcardStatus');
  if (!knopf) { return; }

  var VCARD = [
    'BEGIN:VCARD',
    'VERSION:3.0',
    'FN:Andreas Grundke',
    'N:Grundke;Andreas;;;',
    'ORG:Grundke IT-Service',
    'TITLE:IT-Betreuung für Betriebe',
    'TEL;TYPE=CELL,VOICE:+491782584438',
    'EMAIL;TYPE=WORK:info@grundke-it.de',
    'URL:https://grundke-it.de',
    'ADR;TYPE=WORK:;;Beethovenring 16;Grasbrunn;;85630;Deutschland',
    'NOTE:IT-Betreuung für Betriebe im Münchner Osten. Persönlich statt Ticketsystem.',
    'END:VCARD'
  ].join('\r\n');

  knopf.addEventListener('click', function () {
    var blob = new Blob([VCARD], { type: 'text/vcard;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = 'Andreas-Grundke-IT-Service.vcf';
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 10000);
    if (status) { status.textContent = 'Kontaktdatei geladen. Öffnen und „Kontakt hinzufügen“ tippen.'; }
  });

  /* Service Worker auch von hier anmelden, damit Zum-Startbildschirm-Hinzufuegen greift. */
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(function () {});
    });
  }
})();
