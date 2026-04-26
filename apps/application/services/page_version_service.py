from django.db import transaction
from django.utils import timezone

from apps.content.models import SitePage, SitePageVersion
from sitebuilder.cache import invalidate_tags


class PageVersionService:
    def create_version_from_page(
        self,
        page: SitePage,
        status: str = SitePageVersion.STATUS_DRAFT,
    ) -> SitePageVersion:
        next_version = self.get_next_version_number(page)

        return SitePageVersion.objects.create(
            page=page,
            version=next_version,
            title=page.title,
            layout=page.layout,
            status=status,
            schema=page.schema,
            meta=page.meta,
            cache_config=page.cache_config,
            published_at=page.published_at if status == SitePageVersion.STATUS_PUBLISHED else None,
        )

    def invalidate_page_cache(self, page: SitePage):
        tags = ["page", page.slug]

        cache_tags = page.cache_config.get("tags", [])

        for tag in cache_tags:
            if tag not in tags:
                tags.append(tag)

        invalidate_tags(tags)

    def create_draft(
        self,
        page: SitePage,
        *,
        title: str | None = None,
        layout: str | None = None,
        schema: dict | None = None,
        meta: dict | None = None,
        cache_config: dict | None = None,
    ) -> SitePageVersion:
        next_version = self.get_next_version_number(page)

        return SitePageVersion.objects.create(
            page=page,
            version=next_version,
            title=title if title is not None else page.title,
            layout=layout if layout is not None else page.layout,
            status=SitePageVersion.STATUS_DRAFT,
            schema=schema if schema is not None else page.schema,
            meta=meta if meta is not None else page.meta,
            cache_config=cache_config if cache_config is not None else page.cache_config,
        )

    @transaction.atomic
    def publish_version(
        self,
        version: SitePageVersion,
    ) -> SitePage:
        page = version.page
        now = timezone.now()

        page.title = version.title
        page.layout = version.layout
        page.status = SitePage.STATUS_PUBLISHED
        page.schema = version.schema
        page.meta = version.meta
        page.cache_config = version.cache_config
        page.current_version = version
        page.published_at = now
        page.save()

        (
            page.versions
            .filter(status=SitePageVersion.STATUS_PUBLISHED)
            .exclude(pk=version.pk)
            .update(status=SitePageVersion.STATUS_ARCHIVED)
        )

        version.status = SitePageVersion.STATUS_PUBLISHED
        version.published_at = now
        version.save()

        self.invalidate_page_cache(page)

        return page

    def rollback_to_version(
        self,
        version: SitePageVersion,
    ) -> SitePage:
        return self.publish_version(version)

    def get_next_version_number(self, page: SitePage) -> int:
        last_version = (
            page.versions
            .order_by("-version")
            .first()
        )

        if not last_version:
            return 1

        return last_version.version + 1