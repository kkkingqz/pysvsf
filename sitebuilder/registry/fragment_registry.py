from sitebuilder.contracts.fragment import FragmentSpec
from sitebuilder.registry.base import BaseRegistry


class FragmentRegistry(BaseRegistry):
    item_label = "Fragment"

    def register(self, fragment: FragmentSpec):
        super().register(fragment.name, fragment)


fragment_registry = FragmentRegistry()