from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Theme:
    name: str
    tokens: dict[str, Any] = field(default_factory=dict)
    daisyui_theme: str | None = None

    def get(self, key: str, default: Any = "") -> Any:
        current: Any = self.tokens

        for part in key.split("."):
            if not isinstance(current, dict):
                return default

            if part not in current:
                return default

            current = current[part]

        return current

    def has(self, key: str) -> bool:
        sentinel = object()

        return self.get(key, sentinel) is not sentinel

    def get_group(self, key: str) -> dict[str, Any]:
        value = self.get(key, {})

        if isinstance(value, dict):
            return value

        return {}

    def merged_with(
        self,
        *,
        name: str,
        tokens: dict[str, Any] | None = None,
        daisyui_theme: str | None = None,
    ) -> "Theme":
        merged_tokens = deepcopy(self.tokens)

        if tokens:
            deep_merge(merged_tokens, tokens)

        return Theme(
            name=name,
            tokens=merged_tokens,
            daisyui_theme=daisyui_theme or self.daisyui_theme,
        )


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    for key, value in override.items():
        if (
            key in base
            and isinstance(base[key], dict)
            and isinstance(value, dict)
        ):
            deep_merge(base[key], value)
        else:
            base[key] = deepcopy(value)

    return base