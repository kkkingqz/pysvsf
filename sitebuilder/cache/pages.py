from dataclasses import dataclass, field
from typing import Callable

from django.core.cache import cache

from sitebuilder.cache.keys import make_page_cache_key
from sitebuilder.cache.tags import CacheTagIndex
from sitebuilder.conf import is_page_cache_enabled
from sitebuilder.contracts.context import RenderContext
from sitebuilder.contracts.page import PageSpec


@dataclass
class PageCacheResult:
    content: str
    hit: bool
    key: str | None = None
    enabled: bool = False


@dataclass
class PageCache:
    backend = cache
    tag_index: CacheTagIndex = field(default_factory=CacheTagIndex)

    def get_or_render(
        self,
        page: PageSpec,
        context: RenderContext,
        render_func: Callable[[], object],
    ) -> PageCacheResult:
        if (
            not is_page_cache_enabled()
            or not page.cache
            or not page.cache.enabled
        ):
            rendered = render_func()

            return PageCacheResult(
                content=str(rendered),
                hit=False,
                key=None,
                enabled=False,
            )

        cache_key = make_page_cache_key(
            page=page,
            context=context,
        )

        cached_value = self.backend.get(cache_key)

        if cached_value is not None:
            return PageCacheResult(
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
            timeout=page.cache.ttl,
        )

        self.tag_index.add_key(
            cache_key=cache_key,
            tags=page.cache.tags,
        )

        return PageCacheResult(
            content=rendered_html,
            hit=False,
            key=cache_key,
            enabled=True,
        )

    def invalidate(self, page: PageSpec, context: RenderContext):
        if (
            not is_page_cache_enabled()
            or not page.cache
            or not page.cache.enabled
        ):
            return

        cache_key = make_page_cache_key(
            page=page,
            context=context,
        )

        self.backend.delete(cache_key)