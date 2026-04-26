from django.core.management.base import BaseCommand, CommandError

from sitebuilder.cache import cache_invalidator


class Command(BaseCommand):
    help = "Manage SiteBuilder cache"

    def add_arguments(self, parser):
        subparsers = parser.add_subparsers(dest="action")

        subparsers.add_parser(
            "clear",
            help="Clear all indexed SiteBuilder cache keys",
        )

        tag_parser = subparsers.add_parser(
            "tag",
            help="Invalidate cache by one tag",
        )
        tag_parser.add_argument("tag")

        tags_parser = subparsers.add_parser(
            "tags",
            help="Invalidate cache by multiple tags",
        )
        tags_parser.add_argument("tags", nargs="+")

    def handle(self, *args, **options):
        action = options.get("action")

        if action == "clear":
            deleted = cache_invalidator.invalidate_all()
            self.stdout.write(
                self.style.SUCCESS(
                    f"Cleared {deleted} SiteBuilder cache keys."
                )
            )
            return

        if action == "tag":
            tag = options["tag"]
            deleted = cache_invalidator.invalidate_tag(tag)
            self.stdout.write(
                self.style.SUCCESS(
                    f"Invalidated {deleted} SiteBuilder cache keys for tag '{tag}'."
                )
            )
            return

        if action == "tags":
            tags = options["tags"]
            deleted = cache_invalidator.invalidate_tags(tags)
            self.stdout.write(
                self.style.SUCCESS(
                    f"Invalidated {deleted} SiteBuilder cache keys for tags: {', '.join(tags)}."
                )
            )
            return

        raise CommandError(
            "Unknown action. Use: clear, tag <tag>, or tags <tag1> <tag2> ..."
        )