"""Config Flow (AK 9, AK 10; Design §8.1)."""

from __future__ import annotations

from typing import Any

import pytest
from conftest import DEFAULT_OPTIONS, SENSOR, FakeSwitch
from homeassistant.config_entries import SOURCE_USER
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType, InvalidData
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.brausteuerung.const import DOMAIN

VALID: dict[str, Any] = dict(DEFAULT_OPTIONS)


@pytest.fixture(autouse=True)
def _frontend(mock_frontend: None) -> None:
    """Der Flow lädt die Integration samt Abhängigkeit ``frontend``."""


def _suggested(result: dict[str, Any]) -> dict[str, Any]:
    """Vorbelegung (suggested_value) des angezeigten Formulars."""
    return {
        str(key): (key.description or {}).get("suggested_value")
        for key in result["data_schema"].schema
    }


async def _start(hass: HomeAssistant) -> dict[str, Any]:
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_USER})
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"
    return result


async def test_create_entry(
    hass: HomeAssistant, mock_frontend: None, fake_switch: FakeSwitch
) -> None:
    """Gültige Eingaben → Entry mit Optionen, `data` leer."""
    result = await _start(hass)
    assert result["errors"] == {}
    suggested = _suggested(result)
    assert suggested["hysteresis"] == 1.0
    assert suggested["safety_offset"] == 10.0
    assert suggested["language"] == "en"
    assert suggested["unit"] == "°C"
    assert suggested["sensor_entity"] is None

    result = await hass.config_entries.flow.async_configure(result["flow_id"], VALID)
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "HA-Beer-Brew-Control"
    assert result["data"] == {}
    entry = result["result"]
    assert dict(entry.options) == VALID
    assert entry.runtime_data.sensor_entity == SENSOR


async def test_no_prefill_from_old_helpers(
    hass: HomeAssistant, mock_frontend: None, fake_switch: FakeSwitch
) -> None:
    """Vorhandene v2.x-Helfer werden ignoriert: Standard-Vorbelegung, ``data`` leer."""
    hass.states.async_set("input_text.brau_sensor_entity", SENSOR)
    hass.states.async_set("input_number.brau_hysterese", "0.5")
    hass.states.async_set("input_select.brau_language", "de")

    result = await _start(hass)
    assert _suggested(result) == {
        "sensor_entity": None,
        "heater_entity": None,
        "hysteresis": 1.0,
        "safety_offset": 10.0,
        "language": "en",
        "unit": "°C",
    }
    result = await hass.config_entries.flow.async_configure(result["flow_id"], VALID)
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {}


async def test_single_instance(hass: HomeAssistant) -> None:
    """Zweiter Flow bricht mit ``single_instance_allowed`` ab (AK 9)."""
    MockConfigEntry(domain=DOMAIN, options=DEFAULT_OPTIONS).add_to_hass(hass)
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_USER})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "single_instance_allowed"


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("heater_entity", "light.x"),
        ("sensor_entity", "switch.x"),
        ("hysteresis", 0),
        ("hysteresis", 6),
        ("safety_offset", 21),
        ("safety_offset", -1),
        ("language", "fr"),
        ("unit", "K"),
    ],
)
async def test_selector_errors(hass: HomeAssistant, field: str, value: Any) -> None:
    """Selektor-Stufe: ``InvalidData`` mit dem Feld in ``schema_errors`` (AK 10)."""
    result = await _start(hass)
    with pytest.raises(InvalidData) as exc:
        await hass.config_entries.flow.async_configure(
            result["flow_id"], {**VALID, field: value}
        )
    assert field in exc.value.schema_errors


@pytest.mark.parametrize(
    ("field", "value", "error"),
    [
        ("sensor_entity", "uuid", "invalid_sensor"),
        ("heater_entity", "uuid", "invalid_heater"),
        ("hysteresis", "NaN", "invalid_hysteresis"),
        ("safety_offset", "NaN", "invalid_offset"),
    ],
)
async def test_step_errors(hass: HomeAssistant, field: str, value: Any, error: str) -> None:
    """Step-Stufe: Registry-UUID und NaN → Feldfehler, Formular erneut (AK 10)."""
    if value == "uuid":
        domain = "sensor" if field == "sensor_entity" else "switch"
        value = er.async_get(hass).async_get_or_create(domain, "test", f"uid_{field}").id
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {**VALID, field: value}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {field: error}
    # Die Eingaben bleiben im Formular erhalten.
    assert _suggested(result)["language"] == VALID["language"]
    assert not hass.config_entries.async_entries(DOMAIN)


def _selector_configs(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Konfiguration der Selektoren je Feld."""
    return {
        str(key): getattr(value, "config", {})
        for key, value in result["data_schema"].schema.items()
    }


async def test_sensor_selector_limited_to_temperature(hass: HomeAssistant) -> None:
    """Bugfix 3.1.1: Sensor-Auswahl nur Temperatursensoren, Aktor bleibt switch."""
    configs = _selector_configs(await _start(hass))
    assert configs["sensor_entity"]["domain"] == ["sensor"]
    assert configs["sensor_entity"]["device_class"] == ["temperature"]
    assert configs["heater_entity"]["domain"] == ["switch"]
    assert "device_class" not in configs["heater_entity"]


async def test_sensor_without_device_class_still_accepted(
    hass: HomeAssistant, mock_frontend: None, fake_switch: FakeSwitch
) -> None:
    """device_class filtert nur die Liste im Frontend; die Prüfung bleibt die Domäne."""
    hass.states.async_set("sensor.template_ohne", "65.0", {"unit_of_measurement": "°C"})
    result = await _start(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {**VALID, "sensor_entity": "sensor.template_ohne"}
    )
    await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["result"].options["sensor_entity"] == "sensor.template_ohne"
