from dataclasses import dataclass

from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.registry.schema_registry import (
    ComponentSchemaRegistry,
    component_schema_registry,
)


@dataclass
class ComponentPropsValidator:
    schema_registry: ComponentSchemaRegistry = component_schema_registry
    enabled: bool = True

    def validate(self, spec: ComponentSpec) -> dict:
        props = dict(spec.props)

        if not self.enabled:
            return props

        if not self.schema_registry.has(spec.type):
            return props

        schema = self.schema_registry.get(spec.type)

        return schema.validate(props)