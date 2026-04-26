from dataclasses import dataclass, field
from typing import Callable

from django.core.cache import cache

from sitebuilder.cache.keys import make_fragment_cache_key
from sitebuilder.cache.tags import CacheTagIndex
from sitebuilder.conf import is_fragment_cache_enabled
from sitebuilder.contracts.context import RenderContext
from sitebuilder.contracts.fragment import FragmentSpec


@dataclass
class CacheResult:
    content: str
    hit: bool
    key: str | None = None
    enabled: bool = False


@dataclass
class FragmentCache:
    backend = cache
    tag_index: CacheTagIndex = field(default_factory=CacheTagIndex)

    def get_or_render(
        self,
        fragment: FragmentSpec,
        context: RenderContext,
        render_func: Callable[[], object],
    ) -> CacheResult:
        if (
            not is_fragment_cache_enabled()
            or not fragment.cache
            or not fragment.cache.enabled
        ):
            rendered = render_func()

            return CacheResult(
                content=str(rendered),
                hit=False,
                key=None,
                enabled=False,
            )

        cache_key = make_fragment_cache_key(
            fragment=fragment,
            context=context,
        )

        cached_value = self.backend.get(cache_key)

        if cached_value is not None:
            return CacheResult(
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
            timeout=fragment.cache.ttl,
        )

        self.tag_index.add_key(
            cache_key=cache_key,
            tags=fragment.cache.tags,
        )

        return CacheResult(
            content=rendered_html,
            hit=False,
            key=cache_key,
            enabled=True,
        )

    def invalidate(self, fragment: FragmentSpec, context: RenderContext):
        if (
            not is_fragment_cache_enabled()
            or not fragment.cache
            or not fragment.cache.enabled
        ):
            return

        cache_key = make_fragment_cache_key(
            fragment=fragment,
            context=context,
        )

        self.backend.delete(cache_key)