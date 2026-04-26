from dataclasses import dataclass, field
from typing import Any

from sitebuilder.contracts.theme import Theme


@dataclass
class RenderContext:
    request: Any | None = None
    user: Any | None = None
    theme: Theme | None = None
    extra: dict[str, Any] = field(default_factory=dict)