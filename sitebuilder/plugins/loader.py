from django.conf import settings
from django.utils.module_loading import import_string

from sitebuilder.registry.component_registry import component_registry
from sitebuilder.registry.fragment_registry import fragment_registry
from sitebuilder.registry.layout_registry import layout_registry
from sitebuilder.registry.page_registry import page_registry
from sitebuilder.registry.theme_registry import theme_registry
from sitebuilder.registry.schema_registry import component_schema_registry


_plugins_loaded = False


class PluginLoader:
    def __init__(
        self,
        plugins_paths: list[str] | None = None,
        component_registry=component_registry,
        layout_registry=layout_registry,
        page_registry=page_registry,
        fragment_registry=fragment_registry,
        theme_registry=theme_registry,
        component_schema_registry=component_schema_registry,
    ):
        self.plugins_paths = plugins_paths or []
        self.component_registry = component_registry
        self.layout_registry = layout_registry
        self.page_registry = page_registry
        self.fragment_registry = fragment_registry
        self.theme_registry = theme_registry
        self.component_schema_registry = component_schema_registry
        self.loaded_plugins = []

    def load(self):
        for plugin_path in self.plugins_paths:
            plugin_class = import_string(plugin_path)
            plugin = plugin_class()

            self.loaded_plugins.append(plugin)

            plugin.register_components(self.component_registry)
            plugin.register_layouts(self.layout_registry)
            plugin.register_pages(self.page_registry)
            plugin.register_fragments(self.fragment_registry)
            plugin.register_themes(self.theme_registry)
            plugin.register_schemas(self.component_schema_registry)

        return self.loaded_plugins


def load_plugins(force: bool = False):
    global _plugins_loaded

    if _plugins_loaded and not force:
        return []

    plugins_paths = getattr(settings, "SITEBUILDER_PLUGINS", [])

    loader = PluginLoader(
        plugins_paths=plugins_paths,
    )

    loaded_plugins = loader.load()
    _plugins_loaded = True

    return loaded_plugins