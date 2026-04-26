from django.core.exceptions import ValidationError

from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.renderer.validation import ComponentPropsValidator
from sitebuilder.registry.component_registry import component_registry


class PageSchemaValidator:
    def __init__(self):
        self.props_validator = ComponentPropsValidator(enabled=True)

    def validate(self, schema: dict):
        if not isinstance(schema, dict):
            raise ValidationError("Schema must be a JSON object.")

        slots = schema.get("slots")

        if slots is None:
            raise ValidationError("Schema must contain 'slots' object.")

        if not isinstance(slots, dict):
            raise ValidationError("'slots' must be an object.")

        for slot_name, components in slots.items():
            self.validate_slot(slot_name, components)

    def validate_slot(self, slot_name: str, components):
        if not isinstance(slot_name, str):
            raise ValidationError("Slot name must be a string.")

        if not isinstance(components, list):
            raise ValidationError(
                f"Slot '{slot_name}' must contain a list of components."
            )

        for index, component in enumerate(components):
            path = f"slots.{slot_name}[{index}]"
            self.validate_component(component, path=path)

    def validate_component(self, raw_component: dict, path: str):
        if not isinstance(raw_component, dict):
            raise ValidationError(f"{path}: component must be an object.")

        component_type = raw_component.get("type")

        if not component_type:
            raise ValidationError(f"{path}: component must contain 'type'.")

        if not isinstance(component_type, str):
            raise ValidationError(f"{path}.type: must be a string.")

        if not component_registry.has(component_type):
            raise ValidationError(f"{path}: unknown component type '{component_type}'.")

        props = raw_component.get("props", {})

        if not isinstance(props, dict):
            raise ValidationError(f"{path}.props: must be an object.")

        children = raw_component.get("children", [])

        if not isinstance(children, list):
            raise ValidationError(f"{path}.children: must be a list.")

        cache = raw_component.get("cache")

        if cache is not None:
            self.validate_cache(cache, path=f"{path}.cache")

        spec = ComponentSpec(
            type=component_type,
            props=props,
        )

        try:
            self.props_validator.validate(spec)
        except Exception as exc:
            raise ValidationError(f"{path}: {exc}")

        for index, child in enumerate(children):
            child_path = f"{path}.children[{index}]"
            self.validate_component(child, path=child_path)

    def validate_cache(self, cache: dict, path: str):
        if not isinstance(cache, dict):
            raise ValidationError(f"{path}: cache must be an object.")

        if "enabled" in cache and not isinstance(cache["enabled"], bool):
            raise ValidationError(f"{path}.enabled: must be boolean.")

        if "ttl" in cache and not isinstance(cache["ttl"], int):
            raise ValidationError(f"{path}.ttl: must be integer.")

        if "key" in cache and cache["key"] is not None and not isinstance(cache["key"], str):
            raise ValidationError(f"{path}.key: must be string or null.")

        if "tags" in cache and not isinstance(cache["tags"], list):
            raise ValidationError(f"{path}.tags: must be a list.")

        if "vary" in cache and not isinstance(cache["vary"], list):
            raise ValidationError(f"{path}.vary: must be a list.")

        for tag in cache.get("tags", []):
            if not isinstance(tag, str):
                raise ValidationError(f"{path}.tags: every tag must be string.")

        for vary_item in cache.get("vary", []):
            if not isinstance(vary_item, str):
                raise ValidationError(f"{path}.vary: every item must be string.")