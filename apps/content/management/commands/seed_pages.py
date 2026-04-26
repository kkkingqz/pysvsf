from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.application.services.page_version_service import PageVersionService
from apps.content.models import SitePage, SitePageVersion


class Command(BaseCommand):
    help = "Seed demo pages into database"

    def handle(self, *args, **options):
        now = timezone.now()

        page, created = SitePage.objects.update_or_create(
            slug="db-demo",
            defaults={
                "title": "DB Demo Page",
                "layout": "base",
                "status": SitePage.STATUS_PUBLISHED,
                "schema": {
                    "slots": {
                        "header": [
                            {
                                "type": "navbar",
                                "props": {
                                    "brand": "pysvsf",
                                    "items": [
                                        {
                                            "label": "Главная",
                                            "href": "/",
                                        },
                                        {
                                            "label": "DB Demo",
                                            "href": "/db-demo/",
                                        },
                                    ],
                                },
                            }
                        ],
                        "main": [
                            {
                                "type": "stack",
                                "children": [
                                    {
                                        "type": "badge",
                                        "props": {
                                            "text": "database page",
                                            "variant": "primary",
                                        },
                                    },
                                    {
                                        "type": "heading",
                                        "props": {
                                            "text": "Страница из БД",
                                            "level": 1,
                                        },
                                    },
                                    {
                                        "type": "text",
                                        "props": {
                                            "text": (
                                                "Эта страница загружена из таблицы "
                                                "content_sitepage, а не из Python-файла."
                                            ),
                                        },
                                    },
                                    {
                                        "type": "card",
                                        "props": {
                                            "title": "SQLite сейчас, PostgreSQL/MySQL потом",
                                            "text": (
                                                "Слой repository возвращает PageSpec, "
                                                "поэтому renderer не зависит от конкретной БД."
                                            ),
                                            "variant": "bordered",
                                        },
                                    },
                                ],
                            }
                        ],
                        "footer": [
                            {
                                "type": "footer",
                                "props": {
                                    "text": "© pysvsf — DB-backed page",
                                },
                            }
                        ],
                    }
                },
                "meta": {
                    "source": "seed",
                },
                "cache_config": {
                    "enabled": True,
                    "ttl": 120,
                    "vary": ["theme", "path"],
                    "tags": ["page", "db-demo"],
                },
                "published_at": now,
            },
        )

        if created or not page.current_version:
            version_service = PageVersionService()

            version = version_service.create_version_from_page(
                page,
                status=SitePageVersion.STATUS_PUBLISHED,
            )

            page.current_version = version
            page.save(update_fields=["current_version"])

        action = "Created" if created else "Updated"

        self.stdout.write(
            self.style.SUCCESS(f"{action} page: {page.slug}")
        )