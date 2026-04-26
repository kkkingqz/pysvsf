from sitebuilder.contracts.theme import Theme
from sitebuilder.registry.base import BaseRegistry


class ThemeRegistry(BaseRegistry):
    item_label = "Theme"

    def register(self, theme: Theme):
        super().register(theme.name, theme)


theme_registry = ThemeRegistry()