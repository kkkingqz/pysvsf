from django.conf import settings

from sitebuilder.cache import ComponentCache, FragmentCache, PageCache
from sitebuilder.contracts.context import RenderContext
from sitebuilder.registry.component_registry import component_registry
from sitebuilder.registry.layout_registry import layout_registry
from sitebuilder.registry.schema_registry import component_schema_registry
from sitebuilder.renderer.component import ComponentRenderer
from sitebuilder.renderer.fragment import FragmentRenderer
from sitebuilder.renderer.page import PageRenderer
from sitebuilder.renderer.slot import SlotRenderer
from sitebuilder.renderer.validation import ComponentPropsValidator


class RendererFactory:
    def __init__(
        self,
        component_registry=component_registry,
        layout_registry=layout_registry,
        component_schema_registry=component_schema_registry,
    ):
        self.component_registry = component_registry
        self.layout_registry = layout_registry
        self.component_schema_registry = component_schema_registry

    def create_props_validator(self) -> ComponentPropsValidator:
        enabled = getattr(settings, "SITEBUILDER_VALIDATE_PROPS", True)

        return ComponentPropsValidator(
            schema_registry=self.component_schema_registry,
            enabled=enabled,
        )

    def create_component_renderer(
        self,
        context: RenderContext,
    ) -> ComponentRenderer:
        return ComponentRenderer(
            context=context,
            component_registry=self.component_registry,
            props_validator=self.create_props_validator(),
            component_cache=ComponentCache(),
        )

    def create_slot_renderer(
        self,
        context: RenderContext,
    ) -> SlotRenderer:
        component_renderer = self.create_component_renderer(context)

        return SlotRenderer(
            context=context,
            component_renderer=component_renderer,
        )

    def create_page_renderer(
        self,
        context: RenderContext,
    ) -> PageRenderer:
        slot_renderer = self.create_slot_renderer(context)

        return PageRenderer(
            context=context,
            layout_registry=self.layout_registry,
            slot_renderer=slot_renderer,
            page_cache=PageCache(),
        )

    def create_fragment_renderer(
        self,
        context: RenderContext,
    ) -> FragmentRenderer:
        component_renderer = self.create_component_renderer(context)

        return FragmentRenderer(
            context=context,
            component_renderer=component_renderer,
            fragment_cache=FragmentCache(),
        )