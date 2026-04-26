from dataclasses import dataclass

from htpy import div

from sitebuilder.cache import CacheResult, FragmentCache
from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.fragment import FragmentSpec
from sitebuilder.renderer.base import BaseRenderer
from sitebuilder.renderer.component import ComponentRenderer


@dataclass
class RenderedFragment:
    content: str
    cache_enabled: bool = False
    cache_hit: bool = False
    cache_key: str | None = None

    def __str__(self) -> str:
        return self.content


@dataclass
class FragmentRenderer(BaseRenderer):
    component_renderer: ComponentRenderer
    fragment_cache: FragmentCache | None = None

    def render(self, fragment: FragmentSpec) -> RenderedFragment:
        if self.fragment_cache:
            cache_result = self.fragment_cache.get_or_render(
                fragment=fragment,
                context=self.context,
                render_func=lambda: self._render_uncached(fragment),
            )

            return self._to_rendered_fragment(cache_result)

        rendered = self._render_uncached(fragment)

        return RenderedFragment(
            content=str(rendered),
            cache_enabled=False,
            cache_hit=False,
            cache_key=None,
        )

    def _render_uncached(self, fragment: FragmentSpec):
        rendered_components = [
            self.component_renderer.render(component)
            for component in fragment.components
        ]

        return div[
            rendered_components
        ]

    def _to_rendered_fragment(self, cache_result: CacheResult) -> RenderedFragment:
        return RenderedFragment(
            content=cache_result.content,
            cache_enabled=cache_result.enabled,
            cache_hit=cache_result.hit,
            cache_key=cache_result.key,
        )

    def render_component(self, component: ComponentSpec):
        return self.component_renderer.render(component)

    def render_components(self, components: list[ComponentSpec]):
        rendered_components = [
            self.component_renderer.render(component)
            for component in components
        ]

        return div[
            rendered_components
        ]