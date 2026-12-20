"""Diagnostics for one list: Settings → Devices & services → ⋮ → Download diagnostics.

What an issue report needs - the settings, what is on the list in numbers, how
the sync with each linked to-do list stands, whether HomeBasket is there -
without the items themselves, and without who is followed to the shops.
"""

from __future__ import annotations

from collections import Counter
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import (
    CONF_NOTIFY_SERVICE,
    CONF_NOTIFY_WATCH,
    DOMAIN,
    VERSION,
)
from .store import STATUS_COMPLETED

# Who is followed to the shops, and where the reminder goes, name people.
TO_REDACT = {CONF_NOTIFY_WATCH, CONF_NOTIFY_SERVICE}
REDACTED = "**REDACTED**"


def _redact(settings: dict[str, Any]) -> dict[str, Any]:
    return {
        key: REDACTED if key in TO_REDACT and value else value
        for key, value in settings.items()
    }


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return what is worth attaching to an issue."""
    runtime = hass.data[DOMAIN][entry.entry_id]
    items = runtime.store.items
    homebasket = runtime.products.api

    linked = {}
    for entity_id in runtime.sync.linked_lists:
        state = hass.states.get(entity_id)
        linked[entity_id] = {
            "state": None if state is None else state.state,
            "remembered_items": len(runtime.store.mirror(entity_id)),
        }

    return {
        "version": VERSION,
        "entry": {
            "title": entry.title,
            "version": entry.version,
            "data": _redact(dict(entry.data)),
            "options": _redact(dict(entry.options)),
        },
        "items": {
            "count": len(items),
            "completed": sum(1 for item in items if item.get("status") == STATUS_COMPLETED),
            "by_type": dict(Counter(item.get("type") or "none" for item in items)),
            "with_shop": sum(1 for item in items if item.get("store")),
            "with_product": sum(1 for item in items if item.get("product_code")),
            "with_photo": sum(1 for item in items if runtime.images.has(item.get("uid", ""))),
        },
        "sync": {
            "link_products": runtime.sync.link_products,
            "linked_lists": linked,
        },
        "arrivals": {
            "enabled": runtime.arrivals.enabled,
            "watched": len(runtime.arrivals.watched),
            "shops": len(runtime.stores),
        },
        "homebasket": (
            None
            if homebasket is None
            else {"api_version": getattr(homebasket, "api_version", None)}
        ),
    }
