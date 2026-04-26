from dataclasses import dataclass

from django.conf import settings

from sitebuilder.contracts.theme import Theme
from sitebuilder.registry.theme_registry import ThemeRegistry, theme_registry


@dataclass
class ThemeManager:
    theme_registry: ThemeRegistry = theme_registry

    def get_active_theme(self) -> Theme:
        theme_name = getattr(settings, "SITEBUILDER_THEME", "default")

        return self.theme_registry.get(theme_name)