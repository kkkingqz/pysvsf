from typing import Any


class BaseRegistry:
    item_label = "Item"

    def __init__(self):
        self._items: dict[str, Any] = {}

    def register(self, key: str, item: Any):
        self._items[key] = item

    def get(self, key: str) -> Any:
        try:
            return self._items[key]
        except KeyError:
            available = ", ".join(sorted(self._items.keys()))
            raise KeyError(
                f"{self.item_label} '{key}' is not registered. "
                f"Available {self.item_label.lower()}s: {available}"
            )

    def has(self, key: str) -> bool:
        return key in self._items

    def all(self) -> dict[str, Any]:
        return dict(self._items)

    def clear(self):
        self._items.clear()

    def keys(self) -> list[str]:
        return list(self._items.keys())