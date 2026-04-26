from dataclasses import dataclass, field
from typing import Any

from sitebuilder.contracts.cache import CachePolicy
from sitebuilder.contracts.component import ComponentSpec


@dataclass
class FragmentSpec:
    name: str
    components: list[ComponentSpec] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)
    cache: CachePolicy | None = None