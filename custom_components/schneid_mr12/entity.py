"""Basis-Entity und Geräte-Info-Helfer für Schneid MR-12."""

from typing import Any

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import SchneidModbusCoordinator


def main_device_fields(entry_id: str) -> dict[str, Any]:
    """Felder des Hauptgeräts als einfaches Dict.

    Damit registriert ``async_setup_entry`` das Hauptgerät vor den Plattformen,
    sodass die Untergeräte per ``via_device_id`` (HA 2026.8+) darauf verweisen
    können. ``DeviceInfo`` selbst lässt sich ab HA 2027.12 nicht mehr mit ``**``
    entpacken.
    """
    return {
        "identifiers": {(DOMAIN, entry_id)},
        "name": "Schneid MR-12",
        "manufacturer": "Schneid",
        "model": "MR-12",
    }


def device_info_main(entry_id: str) -> DeviceInfo:
    """Hauptgerät: Schneid MR-12 Übergabestation."""
    return DeviceInfo(**main_device_fields(entry_id))


def device_info_fw(entry_id: str, via_device_id: str) -> DeviceInfo:
    """Sub-Gerät: Fernwärmekreislauf."""
    return DeviceInfo(
        identifiers={(DOMAIN, f"{entry_id}_fw")},
        name="Fernwärme",
        manufacturer="Schneid",
        model="MR-12",
        via_device_id=via_device_id,
    )


def device_info_hk(entry_id: str, hk_idx: int, via_device_id: str) -> DeviceInfo:
    """Sub-Gerät: Heizkreis 0–3."""
    return DeviceInfo(
        identifiers={(DOMAIN, f"{entry_id}_hk{hk_idx}")},
        name=f"Heizkreis {hk_idx}",
        manufacturer="Schneid",
        model="MR-12",
        via_device_id=via_device_id,
    )


def device_info_puffer(entry_id: str, via_device_id: str) -> DeviceInfo:
    """Sub-Gerät: Pufferspeicher."""
    return DeviceInfo(
        identifiers={(DOMAIN, f"{entry_id}_puffer")},
        name="Pufferspeicher",
        manufacturer="Schneid",
        model="MR-12",
        via_device_id=via_device_id,
    )


class SchneidBaseEntity(CoordinatorEntity[SchneidModbusCoordinator]):
    """Gemeinsame Basisklasse für alle Schneid-MR-12-Entitäten."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: SchneidModbusCoordinator,
        entry_id: str,
        unique_suffix: str,
        device_info: DeviceInfo | None = None,
    ) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry_id}_{unique_suffix}"
        self._attr_device_info = device_info or device_info_main(entry_id)
