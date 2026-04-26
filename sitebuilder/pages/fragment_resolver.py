from dataclasses import dataclass

from sitebuilder.contracts.fragment import FragmentSpec
from sitebuilder.registry.fragment_registry import (
    FragmentRegistry,
    fragment_registry,
)


@dataclass
class FragmentResolver:
    fragment_registry: FragmentRegistry = fragment_registry

    def resolve(self, name: str) -> FragmentSpec:
        normalized_name = self.normalize_name(name)

        return self.fragment_registry.get(normalized_name)

    def normalize_name(self, name: str) -> str:
        return name.strip("/")