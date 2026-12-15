# Projektdokumentation und Konventionen

## Zweisprachige Dokumentation

- Die Projektdokumentation existiert zweisprachig: `README.md` ist englisch und
  der Standard (GitHub und HACS zeigen sie an), `README.de.md` ist die deutsche
  Fassung. Beide verlinken sich gegenseitig über den Sprachumschalter unter der
  Hauptüberschrift.
- Jede Änderung an Funktionen, Bedienung, Installation, Versionen,
  Sicherheitshinweisen erfolgt in **beiden** Dateien inhaltsgleich.
- Die README enthält keinen CHANGELOG und keinen Entwicklerteil; Änderungen je
  Version werden in den Beschreibungen der GitHub-Releases festgehalten.
- Struktur, Abschnittsnummern (1–13), Tabellen, Code-Blöcke, Befehle,
  Entity-IDs, Bilder, Badges und Links bleiben in beiden Dateien parallel.
  Interne Anker (`#...`) müssen auf die Überschriften der jeweiligen Sprache
  zeigen.
- UI-Texte der Karte werden in der Sprache der Datei zitiert, und zwar
  wörtlich aus `TRANSLATIONS.en` bzw. `TRANSLATIONS.de` in
  `custom_components/brausteuerung/frontend/brausteuerung-logic.js`.
  HA-Menüpfade in der Sprache der Datei (z. B. „Settings → Devices & services“
  bzw. „Einstellungen → Geräte & Dienste“).
- Die Sicherheitshinweise (unabhängiger Hardware-Übertemperaturschutz/STB,
  Aktor schaltet bei HA-Ausfall ab, nie unbeaufsichtigt) bleiben in beiden
  Sprachen gleich prominent.
- Die Upgrade-Anleitung von 2.x auf 3.x liegt zweisprachig in `UPGRADE_2x.md`
  (englisch) und `UPGRADE_2x.de.md` (deutsch); Abschnitt 13 der READMEs ist
  nur ein Kurzverweis darauf. Beide verlinken sich gegenseitig über den
  Sprachumschalter und zurück auf `README.md` bzw. `README.de.md`. Änderungen
  dort erfolgen ebenfalls in **beiden** Dateien inhaltsgleich.
- `tests/test_repo_consistency.py` prüft die Synchronität beider READMEs und
  beider Upgrade-Dateien und muss grün sein.

## Projektkonventionen

- Versionsangaben einheitlich in `manifest.json`, `package.json`,
  `package-lock.json`, der Versionskonstante `VERSION` der Karte
  (`brausteuerung-card.js`), `README.md` und `README.de.md`.
- Entity-IDs (`sensor.brausteuerung_*` usw.) und die Domäne `brausteuerung`
  bleiben stabil.
- Änderungen an der Sicherheitslogik nur zusammen mit Tests.
