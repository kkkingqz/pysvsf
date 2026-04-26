from dataclasses import dataclass

from django.conf import settings
from django.utils.module_loading import import_string

from sitebuilder.contracts.context import RenderContext
from sitebuilder.contracts.page import PageSpec
from sitebuilder.registry.page_registry import PageRegistry, page_registry


@dataclass
class PageResolver:
    page_registry: PageRegistry = page_registry

    def resolve(
        self,
        slug: str,
        context: RenderContext | None = None,
    ) -> PageSpec:
        normalized_slug = self.normalize_slug(slug)

        preview_page = self.resolve_preview(normalized_slug, context)

        if preview_page:
            return preview_page

        if self.page_registry.has(normalized_slug):
            return self.page_registry.get(normalized_slug)

        db_page = self.resolve_from_repository(normalized_slug)

        if db_page:
            return db_page

        return self.page_registry.get(normalized_slug)

    def resolve_preview(
        self,
        slug: str,
        context: RenderContext | None,
    ) -> PageSpec | None:
        if not context or not context.request:
            return None

        request = context.request
        preview = request.GET.get("preview")

        if not preview:
            return None

        repository = self.get_repository()

        if not repository:
            return None

        if preview == "draft":
            return repository.get_draft_by_slug(slug)

        if preview == "version":
            version_number = request.GET.get("version")

            if not version_number:
                return None

            try:
                version_number_int = int(version_number)
            except ValueError:
                return None

            return repository.get_version_by_slug_and_number(
                slug,
                version_number_int,
            )

        return None

    def resolve_from_repository(self, slug: str) -> PageSpec | None:
        repository = self.get_repository()

        if not repository:
            return None

        return repository.get_published_by_slug(slug)

    def get_repository(self):
        repository_path = getattr(settings, "SITEBUILDER_PAGE_REPOSITORY", None)

        if not repository_path:
            return None

        repository_class = import_string(repository_path)

        return repository_class()

    def normalize_slug(self, slug: str) -> str:
        slug = slug.strip("/")

        if slug == "":
            return "home"

        return slug