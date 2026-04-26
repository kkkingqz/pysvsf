from sitebuilder.contracts.props import ComponentSchema
from sitebuilder.registry.base import BaseRegistry


class ComponentSchemaRegistry(BaseRegistry):
    item_label = "Component schema"

    def register(self, schema: ComponentSchema):
        super().register(schema.name, schema)


component_schema_registry = ComponentSchemaRegistry()