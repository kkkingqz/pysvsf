from sitebuilder.registry.base import BaseRegistry


class ComponentRegistry(BaseRegistry):
    item_label = "Component"


component_registry = ComponentRegistry()