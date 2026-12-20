"""Checks what a list's diagnostics give away, without Home Assistant.

    python3 tests/test_diagnostics.py

Numbers about the list and its sync, yes; the items themselves, and who is
followed to the shops, no.
"""

from __future__ import annotations

import asyncio
import sys
import types
from pathlib import Path

for name in (
    "homeassistant",
    "homeassistant.core",
    "homeassistant.config_entries",
    "homeassistant.helpers",
    "homeassistant.helpers.storage",
    "homeassistant.util",
):
    sys.modules.setdefault(name, types.ModuleType(name))
sys.modules["homeassistant.core"].HomeAssistant = object
sys.modules["homeassistant.config_entries"].ConfigEntry = object
sys.modules["homeassistant.helpers.storage"].Store = object
sys.modules["homeassistant.util"].dt = types.SimpleNamespace(utcnow=lambda: None)

_COMPONENT = Path(__file__).resolve().parent.parent / "custom_components" / "homebasket_lists"
_package = types.ModuleType("homebasket_lists")
_package.__path__ = [str(_COMPONENT)]
sys.modules["homebasket_lists"] = _package

from homebasket_lists import diagnostics  # noqa: E402
from homebasket_lists.const import DOMAIN  # noqa: E402


def check(label: str, actual, expected) -> None:
    if actual != expected:
        raise AssertionError(f"{label}: got {actual!r}, expected {expected!r}")
    print(f"  ok  {label}")


ITEMS = [
    {"uid": "a", "summary": "Кисело мляко", "status": "needs_action", "type": "food", "store": "zone.lidl", "product_code": "380"},
    {"uid": "b", "summary": "Крушки", "status": "completed", "type": "product", "store": None, "product_code": None},
    {"uid": "c", "summary": "Смени филтъра", "status": "needs_action", "type": "task"},
]


async def main() -> None:
    entry = types.SimpleNamespace(
        entry_id="list1",
        title="Пазар",
        version=2,
        data={"name": "Пазар", "linked_lists": ["todo.shopping"]},
        options={
            "notify_watch": ["person.maria", "person.ivan"],
            "notify_service": "notify.mobile_app_maria",
            "notify_arrival": True,
            "stores": ["zone.lidl"],
        },
    )
    runtime = types.SimpleNamespace(
        store=types.SimpleNamespace(items=ITEMS, mirror=lambda entity_id: {"x": {}, "y": {}}),
        images=types.SimpleNamespace(has=lambda uid: uid == "a"),
        products=types.SimpleNamespace(api=types.SimpleNamespace(api_version=2)),
        sync=types.SimpleNamespace(linked_lists=["todo.shopping"], link_products=True),
        arrivals=types.SimpleNamespace(enabled=True, watched=["person.maria", "person.ivan"]),
        stores=["zone.lidl"],
    )
    hass = types.SimpleNamespace(
        data={DOMAIN: {"list1": runtime}},
        states=types.SimpleNamespace(get=lambda entity_id: types.SimpleNamespace(state="2")),
    )

    report = await diagnostics.async_get_config_entry_diagnostics(hass, entry)
    text = repr(report)

    check("the items are counted", report["items"]["count"], 3)
    check("...the ticked ones too", report["items"]["completed"], 1)
    check("...by kind", report["items"]["by_type"], {"food": 1, "product": 1, "task": 1})
    check("...with a shop, a product and a photo", [report["items"][k] for k in ("with_shop", "with_product", "with_photo")], [1, 1, 1])
    check("no item is named", any(item["summary"] in text for item in ITEMS), False)
    check("who is followed to the shops is not given away", "person.maria" in text, False)
    check("...nor where the reminder goes", "mobile_app_maria" in text, False)
    check("...but that someone is, is", report["arrivals"]["watched"], 2)
    check("the other settings are there", report["entry"]["options"]["stores"], ["zone.lidl"])
    check("each linked to-do list shows how it stands", report["sync"]["linked_lists"]["todo.shopping"], {"state": "2", "remembered_items": 2})
    check("and HomeBasket is there, with its API version", report["homebasket"], {"api_version": 2})

    print("\nall diagnostics checks passed")


if __name__ == "__main__":
    asyncio.run(main())
