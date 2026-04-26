from dataclasses import dataclass, field
from typing import Callable

from django.core.cache import cache

from sitebuilder.cache.keys import make_component_cache_key
from sitebuilder.cache.tags import CacheTagIndex
from sitebuilder.conf import is_component_cache_enabled
from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.context import RenderContext


@dataclass
class ComponentCacheResult:
    content: str
    hit: bool
    key: str | None = None
    enabled: bool = False


@dataclass
class ComponentCache:
    backend = cache
    tag_index: CacheTagIndex = field(default_factory=CacheTagIndex)

    def get_or_render(
        self,
        component: ComponentSpec,
        context: RenderContext,
        render_func: Callable[[], object],
    ) -> ComponentCacheResult:
        if (
            not is_component_cache_enabled()
            or not component.cache
            or not component.cache.enabled
        ):
            rendered = render_func()

            return ComponentCacheResult(
                content=str(rendered),
                hit=False,
                key=None,
                enabled=False,
            )

        cache_key = make_component_cache_key(
            component=component,
            context=context,
        )

        cached_value = self.backend.get(cache_key)

        if cached_value is not None:
            return ComponentCacheResult(
                content=cached_value,
                hit=True,
                key=cache_key,
                enabled=True,
            )

        rendered = render_func()
        rendered_html = str(rendered)

        self.backend.set(
            cache_key,
            rendered_html,
            timeout=component.cache.ttl,
        )

        self.tag_index.add_key(
            cache_key=cache_key,
            tags=component.cache.tags,
        )

        return ComponentCacheResult(
            content=rendered_html,
            hit=False,
            key=cache_key,
            enabled=True,
        )

    def invalidate(self, component: ComponentSpec, context: RenderContext):
        if (
            not is_component_cache_enabled()
            or not component.cache
            or not component.cache.enabled
        ):
            return

        cache_key = make_component_cache_key(
            component=component,
            context=context,
        )

        self.backend.delete(cache_key)