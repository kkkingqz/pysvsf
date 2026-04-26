from dataclasses import dataclass

from sitebuilder.cache import PageCache, PageCacheResult
from sitebuilder.contracts.page import PageSpec
from sitebuilder.registry.layout_registry import LayoutRegistry
from sitebuilder.renderer.base import BaseRenderer
from sitebuilder.renderer.slot import SlotRenderer


@dataclass
class RenderedPage:
    content: str
    cache_enabled: bool = False
    cache_hit: bool = False
    cache_key: str | None = None

    def __str__(self) -> str:
        return self.content

    def __html__(self) -> str:
        return self.content


@dataclass
class PageRenderer(BaseRenderer):
    layout_registry: LayoutRegistry
    slot_renderer: SlotRenderer
    page_cache: PageCache | None = None

    def render(self, page: PageSpec) -> RenderedPage:
        if self.page_cache:
            cache_result = self.page_cache.get_or_render(
                page=page,
                context=self.context,
                render_func=lambda: self._render_uncached(page),
            )

            return self._to_rendered_page(cache_result)

        rendered = self._render_uncached(page)

        return RenderedPage(
            content=str(rendered),
            cache_enabled=False,
            cache_hit=False,
            cache_key=None,
        )

    def _render_uncached(self, page: PageSpec):
        layout = self.layout_registry.get(page.layout)
        slots = self.slot_renderer.render(page)

        return layout(
            title=page.title,
            slots=slots,
            context=self.context,
            page=page,
        )

    def _to_rendered_page(self, cache_result: PageCacheResult) -> RenderedPage:
        return RenderedPage(
            content=cache_result.content,
            cache_enabled=cache_result.enabled,
            cache_hit=cache_result.hit,
            cache_key=cache_result.key,
        )