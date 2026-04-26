from django.core.management.base import BaseCommand, CommandError

from apps.application.services.page_version_service import PageVersionService
from apps.content.models import SitePage, SitePageVersion


class Command(BaseCommand):
    help = "Manage SitePage versions"

    def add_arguments(self, parser):
        subparsers = parser.add_subparsers(dest="action")

        create_parser = subparsers.add_parser(
            "create",
            help="Create draft version from current page",
        )
        create_parser.add_argument("slug")

        publish_parser = subparsers.add_parser(
            "publish",
            help="Publish page version",
        )
        publish_parser.add_argument("slug")
        publish_parser.add_argument("version", type=int)

        rollback_parser = subparsers.add_parser(
            "rollback",
            help="Rollback page to version",
        )
        rollback_parser.add_argument("slug")
        rollback_parser.add_argument("version", type=int)

        list_parser = subparsers.add_parser(
            "list",
            help="List page versions",
        )
        list_parser.add_argument("slug")

    def handle(self, *args, **options):
        action = options.get("action")

        if action == "create":
            return self.create_version(options["slug"])

        if action == "publish":
            return self.publish_version(
                options["slug"],
                options["version"],
            )

        if action == "rollback":
            return self.rollback_version(
                options["slug"],
                options["version"],
            )

        if action == "list":
            return self.list_versions(options["slug"])

        raise CommandError(
            "Unknown action. Use: create, publish, rollback, list."
        )

    def get_page(self, slug: str) -> SitePage:
        try:
            return SitePage.objects.get(slug=slug)
        except SitePage.DoesNotExist:
            raise CommandError(f"Page '{slug}' does not exist.")

    def get_version(
        self,
        slug: str,
        version_number: int,
    ) -> SitePageVersion:
        try:
            return SitePageVersion.objects.get(
                page__slug=slug,
                version=version_number,
            )
        except SitePageVersion.DoesNotExist:
            raise CommandError(
                f"Version {version_number} for page '{slug}' does not exist."
            )

    def create_version(self, slug: str):
        page = self.get_page(slug)
        service = PageVersionService()
        version = service.create_version_from_page(page)

        self.stdout.write(
            self.style.SUCCESS(
                f"Created draft version {version.version} for page '{slug}'."
            )
        )

    def publish_version(self, slug: str, version_number: int):
        version = self.get_version(slug, version_number)
        service = PageVersionService()
        page = service.publish_version(version)

        self.stdout.write(
            self.style.SUCCESS(
                f"Published page '{page.slug}' version {version.version}."
            )
        )

    def rollback_version(self, slug: str, version_number: int):
        version = self.get_version(slug, version_number)
        service = PageVersionService()
        page = service.rollback_to_version(version)

        self.stdout.write(
            self.style.SUCCESS(
                f"Rolled back page '{page.slug}' to version {version.version}."
            )
        )

    def list_versions(self, slug: str):
        page = self.get_page(slug)

        versions = page.versions.order_by("-version")

        if not versions:
            self.stdout.write(f"No versions for page '{slug}'.")
            return

        for version in versions:
            marker = ""

            if page.current_version_id == version.id:
                marker = " <-- current"

            self.stdout.write(
                f"v{version.version} | {version.status} | "
                f"{version.title} | {version.updated_at}{marker}"
            )