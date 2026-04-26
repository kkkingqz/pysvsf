from sitebuilder.contracts.page import PageSpec
from sitebuilder.registry.base import BaseRegistry


class PageRegistry(BaseRegistry):
    item_label = "Page"

    def register(self, page: PageSpec):
        super().register(page.slug, page)


page_registry = PageRegistry()