from apps.content.mappers.page_mapper import (
    page_model_to_spec,
    page_version_to_spec,
)
from apps.content.models import SitePage, SitePageVersion
from sitebuilder.contracts.page import PageSpec


class PageRepository:
    def get_published_by_slug(self, slug: str) -> PageSpec | None:
        page = (
            SitePage.objects
            .filter(
                slug=slug,
                status=SitePage.STATUS_PUBLISHED,
            )
            .select_related("current_version")
            .first()
        )

        if not page:
            return None

        return page_model_to_spec(page)

    def get_draft_by_slug(self, slug: str) -> PageSpec | None:
        version = (
            SitePageVersion.objects
            .filter(
                page__slug=slug,
                status=SitePageVersion.STATUS_DRAFT,
            )
            .select_related("page")
            .order_by("-version")
            .first()
        )

        if not version:
            return None

        return page_version_to_spec(version)

    def get_version_by_slug_and_number(
        self,
        slug: str,
        version_number: int,
    ) -> PageSpec | None:
        version = (
            SitePageVersion.objects
            .filter(
                page__slug=slug,
                version=version_number,
            )
            .select_related("page")
            .first()
        )

        if not version:
            return None

        return page_version_to_spec(version)