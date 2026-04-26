from sitebuilder.contracts.cache import CachePolicy
from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.page import PageSpec


def page_model_to_spec(page_model) -> PageSpec:
    schema = page_model.schema or {}

    return PageSpec(
        slug=page_model.slug,
        title=page_model.title,
        layout=page_model.layout,
        slots=_slots_from_schema(schema.get("slots", {})),
        meta=page_model.meta or {},
        cache=_cache_from_config(page_model.cache_config),
    )


def page_version_to_spec(version_model) -> PageSpec:
    schema = version_model.schema or {}

    return PageSpec(
        slug=version_model.page.slug,
        title=version_model.title,
        layout=version_model.layout,
        slots=_slots_from_schema(schema.get("slots", {})),
        meta=version_model.meta or {},
        cache=_cache_from_config(version_model.cache_config),
    )


def _slots_from_schema(raw_slots: dict) -> dict[str, list[ComponentSpec]]:
    slots = {}

    for slot_name, raw_components in raw_slots.items():
        slots[slot_name] = [
            _component_from_schema(raw_component)
            for raw_component in raw_components
        ]

    return slots


def _component_from_schema(raw_component: dict) -> ComponentSpec:
    return ComponentSpec(
        type=raw_component["type"],
        props=raw_component.get("props", {}),
        children=[
            _component_from_schema(child)
            for child in raw_component.get("children", [])
        ],
        cache=_cache_from_config(raw_component.get("cache")),
    )


def _cache_from_config(raw_cache: dict | None) -> CachePolicy | None:
    if not raw_cache:
        return None

    return CachePolicy(
        enabled=raw_cache.get("enabled", False),
        ttl=raw_cache.get("ttl", 300),
        key=raw_cache.get("key"),
        tags=raw_cache.get("tags", []),
        vary=raw_cache.get("vary", []),
    )