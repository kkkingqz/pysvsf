from django.contrib import admin

from apps.content.models import SitePage, SitePageVersion


class SitePageVersionInline(admin.TabularInline):
    model = SitePageVersion
    extra = 0
    fields = [
        "version",
        "title",
        "status",
        "created_at",
        "updated_at",
        "published_at",
    ]
    readonly_fields = [
        "created_at",
        "updated_at",
        "published_at",
    ]
    ordering = ["-version"]


@admin.register(SitePage)
class SitePageAdmin(admin.ModelAdmin):
    list_display = [
        "slug",
        "title",
        "layout",
        "status",
        "current_version",
        "updated_at",
        "published_at",
    ]

    list_filter = [
        "status",
        "layout",
    ]

    search_fields = [
        "slug",
        "title",
    ]

    readonly_fields = [
        "created_at",
        "updated_at",
    ]

    inlines = [
        SitePageVersionInline,
    ]


@admin.register(SitePageVersion)
class SitePageVersionAdmin(admin.ModelAdmin):
    list_display = [
        "page",
        "version",
        "title",
        "status",
        "updated_at",
        "published_at",
    ]

    list_filter = [
        "status",
        "layout",
    ]

    search_fields = [
        "page__slug",
        "title",
    ]

    readonly_fields = [
        "created_at",
        "updated_at",
    ]