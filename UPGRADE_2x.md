# Upgrading from version 2.x to 3.x

🇬🇧 **English** · 🇩🇪 [Deutsch](UPGRADE_2x.de.md)

← Back to the [README](README.md)

There is **no automatic takeover** from version 2.x. Upgrading is only possible by
**uninstalling** the old version completely and then **installing** the new
version. Settings, recipes and the recipe library are **not** transferred.

> ⚠️ **Safety:** The old and the new version must **never run at the same time**,
> otherwise two systems control the same heater. Remove the old version
> **completely** before you install version 3. Version 3 does not detect leftovers
> of the old version.

**Note down before uninstalling** (so you do not have to search for them later).
You find the values of the old helpers under **Settings → Devices & services →
Helpers** or **Developer tools → States**:

- Entity ID of the temperature sensor: value of `input_text.brau_sensor_entity`.
- Entity ID of the heater actuator: value of `input_text.brau_heater_entity`.
- Hysteresis (`input_number.brau_hysterese`), safety offset
  (`input_number.brau_sicherheits_offset`), language (`input_select.brau_language`)
  and unit (`input_select.brau_unit`).
- All rests of your recipes (name, target temperature, hold time): the active
  recipe in the old card and every recipe in its library (📋).

**Remove the old version, in exactly this order:**
1. Stop any running brew and switch the heater actuator **off** (in the old card
   or directly at the actuator). From the next step on, no software controls the
   heater until version 3 is set up.
2. Remove the dashboard resource `/local/brausteuerung-card.js`
   (**Settings → Dashboards → Resources**).
3. Delete the 5 automations listed in the table below. Recommended: in the UI
   under **Settings → Automations & scenes**, search for “Brausteuerung” and delete
   them there. Alternatively, remove them from `automations.yaml` by their `id`.
4. Remove all 13 helpers from `configuration.yaml`:
   `input_text.brau_rezept_json`, `input_text.brau_rezept_name`,
   `input_text.brau_sensor_entity`, `input_text.brau_heater_entity`,
   `input_select.brau_status`, `input_select.brau_language`,
   `input_select.brau_unit`, `input_number.brau_aktuelle_stufe`,
   `input_number.brau_solltemperatur`, `input_number.brau_sicherheits_offset`,
   `input_number.brau_hysterese`, `timer.brau_raststufe`,
   `input_button.brau_naechste_rast`.
5. Delete the files `www/brausteuerung-card.js` and `www/brausteuerung-logic.js`
   in your configuration folder.
6. Restart Home Assistant and reload the browser.
7. Check that nothing is left: none of the 5 entity IDs from the table and none
   of the 13 helpers appear under **Developer tools → States**, the resource is
   gone and both files are deleted. The heater actuator is still off. If you
   removed the automations by hand from `automations.yaml`, their registry
   entries stay visible as “unavailable”; delete them under **Settings → Devices &
   services → Entities**.

The 5 automations of version 2.x (the entity ID is derived from the alias and
differs from the `id` for three of them):

| Alias | `id` (automations.yaml) | Entity ID (Developer tools → States) |
|---|---|---|
| Brausteuerung - Raststufe | `brausteuerung_raststufe` | `automation.brausteuerung_raststufe` |
| Brausteuerung - Notaus | `brausteuerung_notaus` | `automation.brausteuerung_notaus` |
| Brausteuerung - Manueller Stufenwechsel | `brausteuerung_manueller_wechsel` | `automation.brausteuerung_manueller_stufenwechsel` |
| Brausteuerung - Übertemperaturschutz | `brausteuerung_uebertemperatur` | `automation.brausteuerung_ubertemperaturschutz` |
| Brausteuerung - Kommunikationsverlust | `brausteuerung_komm_verlust` | `automation.brausteuerung_kommunikationsverlust` |

If you renamed an automation, its entity ID may differ; search for
“brausteuerung” under **Developer tools → States**.

**Only then** install version 3 as described in [section 4](README.md#4-installation-via-hacs--marketplace),
set it up with the noted values and create your recipes again (and save them in
the library). After the setup, check once more that the heater actuator is off.
