from sitebuilder.plugins import SiteBuilderPlugin

from apps.web.fragments.demo import demo_card_fragment
from apps.web.pages.about import about_page
from apps.web.pages.home import home_page
from apps.web.themes.dark import dark_theme
from apps.web.pages.components import components_page


class WebPlugin(SiteBuilderPlugin):
    name = "web"
    version = "0.1.0"

    def register_pages(self, registry):
        registry.register(home_page)
        registry.register(about_page)
        registry.register(components_page)

    def register_fragments(self, registry):
        registry.register(demo_card_fragment)

    def register_themes(self, registry):
        registry.register(dark_theme)