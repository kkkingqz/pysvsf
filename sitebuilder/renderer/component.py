from dataclasses import dataclass
from inspect import signature

from django.utils.safestring import mark_safe

from sitebuilder.cache import ComponentCache
from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.registry.component_registry import ComponentRegistry
from sitebuilder.renderer.base import BaseRenderer
from sitebuilder.renderer.validation import ComponentPropsValidator


@dataclass
class RenderedComponent:
    content: str
    cache_enabled: bool = False
    cache_hit: bool = False
    cache_key: str | None = None

    def __str__(self) -> str:
        return self.content

    def __html__(self) -> str:
        return self.content


@dataclass
class ComponentRenderer(BaseRenderer):
    component_registry: ComponentRegistry
    props_validator: ComponentPropsValidator | None = None
    component_cache: ComponentCache | None = None

    def render(self, spec: ComponentSpec):
        if self.component_cache:
            cache_result = self.component_cache.get_or_render(
                component=spec,
                context=self.context,
                render_func=lambda: self._render_uncached(spec),
            )

            if cache_result.enabled:
                return RenderedComponent(
                    content=cache_result.content,
                    cache_enabled=cache_result.enabled,
                    cache_hit=cache_result.hit,
                    cache_key=cache_result.key,
                )

            return mark_safe(cache_result.content)

        return self._render_uncached(spec)

    def _render_uncached(self, spec: ComponentSpec):
        component = self.component_registry.get(spec.type)

        rendered_children = [
            self.render(child)
            for child in spec.children
        ]

        props = self._validate_props(spec)

        if rendered_children:
            props["children"] = rendered_children

        if self._accepts_argument(component, "theme"):
            props["theme"] = self.context.theme

        if self._accepts_argument(component, "context"):
            props["context"] = self.context

        return component(**props)

    def _validate_props(self, spec: ComponentSpec) -> dict:
        if self.props_validator is None:
            return dict(spec.props)

        return self.props_validator.validate(spec)

    def _accepts_argument(self, component, argument_name: str) -> bool:
        component_signature = signature(component)

        return argument_name in component_signature.parameters