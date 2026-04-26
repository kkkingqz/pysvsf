from django.apps import AppConfig


class SiteBuilderConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "sitebuilder"

    def ready(self):
        from sitebuilder.plugins.loader import load_plugins
        from sitebuilder.registry.defaults import register_defaults

        register_defaults()
        load_plugins()