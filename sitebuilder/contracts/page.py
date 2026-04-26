from dataclasses import dataclass, field
from typing import Any

from sitebuilder.contracts.cache import CachePolicy
from sitebuilder.contracts.component import ComponentSpec


@dataclass
class PageSpec:
    slug: str
    title: str
    layout: str = "base"
    slots: dict[str, list[ComponentSpec]] = field(default_factory=dict)
    meta: dict[str, Any] = field(default_factory=dict)
    cache: CachePolicy | None = None