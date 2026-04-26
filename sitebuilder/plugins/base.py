from dataclasses import dataclass


@dataclass
class SiteBuilderPlugin:
    name: str = "base"
    version: str = "0.1.0"

    def register_components(self, registry):
        pass

    def register_layouts(self, registry):
        pass

    def register_pages(self, registry):
        pass

    def register_fragments(self, registry):
        pass

    def register_themes(self, registry):
        pass

    def register_urls(self):
        return []
        
    def register_schemas(self, registry):
        pass