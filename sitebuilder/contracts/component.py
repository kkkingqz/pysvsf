from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from sitebuilder.contracts.cache import CachePolicy


@dataclass
class ComponentSpec:
    type: str
    props: dict[str, Any] = field(default_factory=dict)
    children: list["ComponentSpec"] = field(default_factory=list)
    cache: CachePolicy | None = None