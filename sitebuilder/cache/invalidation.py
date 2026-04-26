from dataclasses import dataclass, field

from sitebuilder.cache.components import ComponentCache
from sitebuilder.cache.fragments import FragmentCache
from sitebuilder.cache.pages import PageCache
from sitebuilder.cache.tags import CacheTagIndex
from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.context import RenderContext
from sitebuilder.contracts.fragment import FragmentSpec
from sitebuilder.contracts.page import PageSpec


@dataclass
class CacheInvalidator:
    page_cache: PageCache = field(default_factory=PageCache)
    fragment_cache: FragmentCache = field(default_factory=FragmentCache)
    component_cache: ComponentCache = field(default_factory=ComponentCache)
    tag_index: CacheTagIndex = field(default_factory=CacheTagIndex)

    def invalidate_page(
        self,
        page: PageSpec,
        context: RenderContext,
    ):
        self.page_cache.invalidate(page, context)

    def invalidate_fragment(
        self,
        fragment: FragmentSpec,
        context: RenderContext,
    ):
        self.fragment_cache.invalidate(fragment, context)

    def invalidate_component(
        self,
        component: ComponentSpec,
        context: RenderContext,
    ):
        self.component_cache.invalidate(component, context)

    def invalidate_tag(self, tag: str) -> int:
        return self.tag_index.invalidate_tag(tag)

    def invalidate_tags(self, tags: list[str]) -> int:
        return self.tag_index.invalidate_tags(tags)

    def invalidate_all(self) -> int:
        return self.tag_index.invalidate_all()


cache_invalidator = CacheInvalidator()