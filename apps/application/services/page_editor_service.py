from apps.application.services.page_version_service import PageVersionService
from apps.content.models import SitePage, SitePageVersion
from sitebuilder.builder.document import ComponentNode
from sitebuilder.builder.mutations import DocumentEditor
from sitebuilder.builder.palette import get_component_template
from sitebuilder.builder.paths import parse_node_path
from sitebuilder.builder.serializer import document_from_schema, document_to_schema


class PageEditorService:
    def __init__(self):
        self.version_service = PageVersionService()

    def get_or_create_working_draft(self, page: SitePage) -> SitePageVersion:
        latest_draft = (
            page.versions
            .filter(status=SitePageVersion.STATUS_DRAFT)
            .order_by("-version")
            .first()
        )

        if latest_draft:
            return latest_draft

        return self.version_service.create_version_from_page(page)

    def load_document(self, version: SitePageVersion):
        return document_from_schema(version.schema or {"slots": {}})

    def save_document(self, version: SitePageVersion, document):
        version.schema = document_to_schema(document)
        version.save(update_fields=["schema", "updated_at"])

    def add_component(
        self,
        version: SitePageVersion,
        *,
        component_type: str,
        slot: str,
        parent_path: str | None = None,
    ):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        template = get_component_template(component_type)

        node = ComponentNode(
            type=template.type,
            props=template.default_props.copy(),
            children=[],
        )

        if parent_path:
            editor.add_child(parse_node_path(parent_path), node)
        else:
            editor.add_to_slot(slot, node)

        self.save_document(version, document)

    def remove_component(self, version: SitePageVersion, path: str):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        editor.remove_node(parse_node_path(path))
        self.save_document(version, document)

    def duplicate_component(self, version: SitePageVersion, path: str):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        editor.duplicate_node(parse_node_path(path))
        self.save_document(version, document)

    def move_component_up(self, version: SitePageVersion, path: str):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        editor.move_up(parse_node_path(path))
        self.save_document(version, document)

    def move_component_down(self, version: SitePageVersion, path: str):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        editor.move_down(parse_node_path(path))
        self.save_document(version, document)

    def update_component_props(
        self,
        version: SitePageVersion,
        path: str,
        props: dict,
    ):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        editor.update_props(parse_node_path(path), props)
        self.save_document(version, document)

    def update_component_cache(
        self,
        version: SitePageVersion,
        path: str,
        cache: dict | None,
    ):
        document = self.load_document(version)
        editor = DocumentEditor(document)
        editor.update_cache(parse_node_path(path), cache)
        self.save_document(version, document)