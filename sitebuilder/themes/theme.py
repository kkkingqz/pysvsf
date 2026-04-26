from dataclasses import dataclass, field
from typing import Any


@dataclass
class Theme:
    name: str
    tokens: dict[str, Any] = field(default_factory=dict)
    daisyui_theme: str | None = None

    def get(self, key: str, default: Any = "") -> Any:
        return self.tokens.get(key, default)

    def has(self, key: str) -> bool:
        return key in self.tokens