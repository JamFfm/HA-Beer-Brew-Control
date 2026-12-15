# Wechsel von Version 2.x auf 3.x

🇬🇧 [English](UPGRADE_2x.md) · 🇩🇪 **Deutsch**

← Zurück zur [README](README.de.md)

Es gibt **keine automatische Übernahme** aus Version 2.x. Ein Wechsel ist nur durch
vollständige **Deinstallation** der alten und anschließende **Neuinstallation** der
neuen Version möglich. Einstellungen, Rezepte und Rezept-Bibliothek werden **nicht**
übernommen.

> ⚠️ **Sicherheit:** Alte und neue Version dürfen **nie gleichzeitig laufen**, sonst
> steuern zwei Systeme dieselbe Heizung. Die alte Version **vollständig** entfernen,
> bevor Version 3 installiert wird. Version 3 erkennt Reste der alten Version nicht.

**Vor der Deinstallation notieren** (damit du sie später nicht suchen musst). Die
Werte der alten Helfer findest du unter **Einstellungen → Geräte & Dienste → Helfer**
bzw. **Entwicklerwerkzeuge → Zustände**:

- Entity-ID des Temperatursensors: Wert von `input_text.brau_sensor_entity`.
- Entity-ID des Heizungs-Aktors: Wert von `input_text.brau_heater_entity`.
- Hysterese (`input_number.brau_hysterese`), Sicherheits-Offset
  (`input_number.brau_sicherheits_offset`), Sprache (`input_select.brau_language`)
  und Einheit (`input_select.brau_unit`).
- Alle Rasten deiner Rezepte (Name, Solltemperatur, Haltezeit): das aktive Rezept in
  der alten Karte und jedes Rezept ihrer Bibliothek (📋).

**Alte Version entfernen, in genau dieser Reihenfolge:**
1. Einen laufenden Brauvorgang beenden und den Heizungs-Aktor **ausschalten** (in
   der alten Karte oder direkt am Aktor). Ab dem nächsten Schritt steuert keine
   Software die Heizung, bis Version 3 eingerichtet ist.
2. Dashboard-Ressource `/local/brausteuerung-card.js` entfernen
   (**Einstellungen → Dashboards → Ressourcen**).
3. Die 5 Automationen aus der Tabelle unten löschen. Empfohlen: in der Oberfläche
   unter **Einstellungen → Automationen & Szenen** nach „Brausteuerung“ suchen und
   sie dort löschen. Alternativ anhand ihrer `id` aus der `automations.yaml`
   entfernen.
4. Alle 13 Helfer aus der `configuration.yaml` entfernen:
   `input_text.brau_rezept_json`, `input_text.brau_rezept_name`,
   `input_text.brau_sensor_entity`, `input_text.brau_heater_entity`,
   `input_select.brau_status`, `input_select.brau_language`,
   `input_select.brau_unit`, `input_number.brau_aktuelle_stufe`,
   `input_number.brau_solltemperatur`, `input_number.brau_sicherheits_offset`,
   `input_number.brau_hysterese`, `timer.brau_raststufe`,
   `input_button.brau_naechste_rast`.
5. Die Dateien `www/brausteuerung-card.js` und `www/brausteuerung-logic.js` im
   Konfigurationsordner löschen.
6. Home Assistant neu starten und den Browser neu laden.
7. Prüfen, dass nichts übrig ist: Keine der 5 Entity-IDs aus der Tabelle und keiner
   der 13 Helfer erscheint unter **Entwicklerwerkzeuge → Zustände**, die Ressource ist
   entfernt und beide Dateien sind gelöscht. Der Heizungs-Aktor ist weiterhin aus.
   Wurden die Automationen von Hand aus der `automations.yaml` entfernt, bleiben ihre
   Registry-Einträge als „nicht verfügbar“ sichtbar; diese unter **Einstellungen →
   Geräte & Dienste → Entitäten** löschen.

Die 5 Automationen der Version 2.x (die Entity-ID wird aus dem Alias abgeleitet und
weicht bei dreien von der `id` ab):

| Alias | `id` (automations.yaml) | Entity-ID (Entwicklerwerkzeuge → Zustände) |
|---|---|---|
| Brausteuerung - Raststufe | `brausteuerung_raststufe` | `automation.brausteuerung_raststufe` |
| Brausteuerung - Notaus | `brausteuerung_notaus` | `automation.brausteuerung_notaus` |
| Brausteuerung - Manueller Stufenwechsel | `brausteuerung_manueller_wechsel` | `automation.brausteuerung_manueller_stufenwechsel` |
| Brausteuerung - Übertemperaturschutz | `brausteuerung_uebertemperatur` | `automation.brausteuerung_ubertemperaturschutz` |
| Brausteuerung - Kommunikationsverlust | `brausteuerung_komm_verlust` | `automation.brausteuerung_kommunikationsverlust` |

Falls du eine Automation umbenannt hast, kann ihre Entity-ID abweichen; unter
**Entwicklerwerkzeuge → Zustände** nach „brausteuerung“ suchen.

**Erst dann** Version 3 wie in [Abschnitt 4](README.de.md#4-installation-über-hacs--marketplace) beschrieben
installieren, mit den notierten Werten einrichten und die Rezepte neu anlegen (und in
der Bibliothek speichern). Nach der Einrichtung noch einmal prüfen, dass der
Heizungs-Aktor aus ist.
