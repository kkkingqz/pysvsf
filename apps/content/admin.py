import json

from django import forms
from django.contrib import admin, messages
from django.urls import reverse
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from apps.application.services.page_version_service import PageVersionService
from apps.content.models import SitePage, SitePageVersion

from django.core.exceptions import ValidationError

from apps.content.validators.page_schema import PageSchemaValidator


class PrettyJSONWidget(forms.Textarea):
    def format_value(self, value):
        if value in ("", None):
            return "{}"

        if isinstance(value, str):
            try:
                value = json.loads(value)
            except json.JSONDecodeError:
                return value

        return json.dumps(
            value,
            indent=2,
            ensure_ascii=False,
        )


class SitePageAdminForm(forms.ModelForm):
    class Meta:
        model = SitePage
        fields = "__all__"
        widgets = {
            "schema": PrettyJSONWidget(attrs={"rows": 24, "cols": 120}),
            "meta": PrettyJSONWidget(attrs={"rows": 8, "cols": 120}),
            "cache_config": PrettyJSONWidget(attrs={"rows": 8, "cols": 120}),
        }

    def clean_schema(self):
        schema = self.cleaned_data["schema"]

        validator = PageSchemaValidator()

        try:
            validator.validate(schema)
        except ValidationError:
            raise
        except Exception as exc:
            raise ValidationError(str(exc))

        return schema

    def clean_cache_config(self):
        cache_config = self.cleaned_data["cache_config"]

        validate_cache_config(cache_config)

        return cache_config


class SitePageVersionAdminForm(forms.ModelForm):
    class Meta:
        model = SitePageVersion
        fields = "__all__"
        widgets = {
            "schema": PrettyJSONWidget(attrs={"rows": 24, "cols": 120}),
            "meta": PrettyJSONWidget(attrs={"rows": 8, "cols": 120}),
            "cache_config": PrettyJSONWidget(attrs={"rows": 8, "cols": 120}),
        }

    def clean_schema(self):
        schema = self.cleaned_data["schema"]

        validator = PageSchemaValidator()

        try:
            validator.validate(schema)
        except ValidationError:
            raise
        except Exception as exc:
            raise ValidationError(str(exc))

        return schema

    def clean_cache_config(self):
        cache_config = self.cleaned_data["cache_config"]

        validate_cache_config(cache_config)

        return cache_config


class SitePageVersionInline(admin.TabularInline):
    model = SitePageVersion
    extra = 0

    fields = [
        "version",
        "title",
        "status_badge",
        "preview_link",
        "created_at",
        "updated_at",
        "published_at",
    ]

    readonly_fields = [
        "version",
        "title",
        "status_badge",
        "preview_link",
        "created_at",
        "updated_at",
        "published_at",
    ]

    ordering = ["-version"]

    def has_add_permission(self, request, obj=None):
        return False

    def status_badge(self, obj):
        return render_status_badge(obj.status)

    status_badge.short_description = "Status"

    def preview_link(self, obj):
        if not obj.pk:
            return "-"

        url = f"/{obj.page.slug}/?preview=version&version={obj.version}"

        return format_html(
            '<a href="{}" target="_blank">Preview v{}</a>',
            url,
            obj.version,
        )

    preview_link.short_description = "Preview"


@admin.register(SitePage)
class SitePageAdmin(admin.ModelAdmin):
    form = SitePageAdminForm

    list_display = [
        "slug",
        "title",
        "layout",
        "status_badge",
        "current_version_display",
        "public_link",
        "draft_preview_link",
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
        "published_at",
        "current_version",
        "public_link",
        "draft_preview_link",
        "version_history_hint",
        "published_preview_iframe",
        "draft_preview_iframe",
        "visual_editor_link",
    ]

    fieldsets = [
        (
            "Page",
            {
                "fields": [
                    "slug",
                    "title",
                    "layout",
                    "status",
                    "current_version",
                ]
            },
        ),
        (
            "Content",
            {
                "fields": [
                    "schema",
                    "meta",
                    "cache_config",
                ]
            },
        ),
        (
            "Preview",
            {
                "fields": [
                    "public_link",
                    "draft_preview_link",
                    "version_history_hint",
                    "published_preview_iframe",
                    "draft_preview_iframe",
                    "visual_editor_link",
                ]
            },
        ),
        (
            "Timestamps",
            {
                "fields": [
                    "created_at",
                    "updated_at",
                    "published_at",
                ]
            },
        ),
    ]

    inlines = [
        SitePageVersionInline,
    ]

    actions = [
        "create_draft_from_page",
        "publish_current_snapshot_as_version",
    ]

    def visual_editor_link(self, obj):
        if not obj.pk:
            return "-"

        url = reverse("editor:open-page", kwargs={"page_id": obj.pk})

        return format_html(
            '<a class="button" href="{}" target="_blank">Open visual editor</a>',
            url,
        )

    visual_editor_link.short_description = "Visual editor"

    def published_preview_iframe(self, obj):
        if not obj.pk:
            return "-"

        return render_preview_iframe(f"/{obj.slug}/")

    published_preview_iframe.short_description = "Published preview"


    def draft_preview_iframe(self, obj):
        if not obj.pk:
            return "-"

        return render_preview_iframe(f"/{obj.slug}/?preview=draft")

    draft_preview_iframe.short_description = "Latest draft preview"

    def status_badge(self, obj):
        return render_status_badge(obj.status)

    status_badge.short_description = "Status"

    def current_version_display(self, obj):
        if not obj.current_version:
            return "-"

        return f"v{obj.current_version.version}"

    current_version_display.short_description = "Current"

    def public_link(self, obj):
        if not obj.pk:
            return "-"

        url = f"/{obj.slug}/"

        return format_html(
            '<a href="{}" target="_blank">Open published page</a>',
            url,
        )

    public_link.short_description = "Published URL"

    def draft_preview_link(self, obj):
        if not obj.pk:
            return "-"

        url = f"/{obj.slug}/?preview=draft"

        return format_html(
            '<a href="{}" target="_blank">Preview latest draft</a>',
            url,
        )

    draft_preview_link.short_description = "Draft preview"

    def version_history_hint(self, obj):
        if not obj.pk:
            return "-"

        versions_url = (
            reverse("admin:content_sitepageversion_changelist")
            + f"?page__id__exact={obj.pk}"
        )

        return format_html(
            '<a href="{}">Open full version history</a>',
            versions_url,
        )

    version_history_hint.short_description = "Versions"

    @admin.action(description="Create draft version from selected page")
    def create_draft_from_page(self, request, queryset):
        service = PageVersionService()
        created_count = 0

        for page in queryset:
            service.create_version_from_page(page)
            created_count += 1

        self.message_user(
            request,
            f"Created {created_count} draft version(s).",
            level=messages.SUCCESS,
        )

    @admin.action(description="Create published version from current page snapshot")
    def publish_current_snapshot_as_version(self, request, queryset):
        service = PageVersionService()
        published_count = 0

        for page in queryset:
            version = service.create_version_from_page(
                page,
                status=SitePageVersion.STATUS_DRAFT,
            )
            service.publish_version(version)
            published_count += 1

        self.message_user(
            request,
            f"Published {published_count} version(s).",
            level=messages.SUCCESS,
        )


@admin.register(SitePageVersion)
class SitePageVersionAdmin(admin.ModelAdmin):
    form = SitePageVersionAdminForm

    list_display = [
        "page",
        "version",
        "title",
        "layout",
        "status_badge",
        "preview_link",
        "is_current",
        "updated_at",
        "published_at",
    ]

    list_filter = [
        "status",
        "layout",
        "page",
    ]

    search_fields = [
        "page__slug",
        "title",
    ]

    readonly_fields = [
        "created_at",
        "updated_at",
        "published_at",
        "preview_link",
        "preview_iframe",
        "is_current",
        "visual_editor_link",
    ]

    fieldsets = [
        (
            "Version",
            {
                "fields": [
                    "page",
                    "version",
                    "title",
                    "layout",
                    "status",
                    "is_current",
                ]
            },
        ),
        (
            "Content",
            {
                "fields": [
                    "schema",
                    "meta",
                    "cache_config",
                ]
            },
        ),
        (
            "Preview",
            {
                "fields": [
                    "preview_link",
                    "preview_iframe",
                    "visual_editor_link",
                ]
            },
        ),
        (
            "Timestamps",
            {
                "fields": [
                    "created_at",
                    "updated_at",
                    "published_at",
                ]
            },
        ),
    ]

    actions = [
        "publish_versions",
        "rollback_to_versions",
        "archive_versions",
    ]

    def visual_editor_link(self, obj):
        if not obj.pk:
            return "-"

        url = reverse("editor:version-editor", kwargs={"version_id": obj.pk})

        return format_html(
            '<a class="button" href="{}" target="_blank">Open this version in visual editor</a>',
            url,
        )

    visual_editor_link.short_description = "Visual editor"    

    def preview_iframe(self, obj):
        if not obj.pk:
            return "-"

        url = f"/{obj.page.slug}/?preview=version&version={obj.version}"

        return render_preview_iframe(url)

    preview_iframe.short_description = "Live preview"

    def status_badge(self, obj):
        return render_status_badge(obj.status)

    status_badge.short_description = "Status"

    def preview_link(self, obj):
        if not obj.pk:
            return "-"

        url = f"/{obj.page.slug}/?preview=version&version={obj.version}"

        return format_html(
            '<a href="{}" target="_blank">Preview v{}</a>',
            url,
            obj.version,
        )

    preview_link.short_description = "Preview"

    def is_current(self, obj):
        if not obj.pk:
            return "-"

        if obj.page.current_version_id == obj.id:
            return mark_safe("✅ current")

        return "—"

    is_current.short_description = "Current"

    @admin.action(description="Publish selected version(s)")
    def publish_versions(self, request, queryset):
        service = PageVersionService()
        published_count = 0

        for version in queryset.select_related("page"):
            service.publish_version(version)
            published_count += 1

        self.message_user(
            request,
            f"Published {published_count} version(s).",
            level=messages.SUCCESS,
        )

    @admin.action(description="Rollback page to selected version(s)")
    def rollback_to_versions(self, request, queryset):
        service = PageVersionService()
        rollback_count = 0

        for version in queryset.select_related("page"):
            service.rollback_to_version(version)
            rollback_count += 1

        self.message_user(
            request,
            f"Rolled back {rollback_count} page(s).",
            level=messages.SUCCESS,
        )

    @admin.action(description="Archive selected version(s)")
    def archive_versions(self, request, queryset):
        updated = queryset.update(status=SitePageVersion.STATUS_ARCHIVED)

        self.message_user(
            request,
            f"Archived {updated} version(s).",
            level=messages.SUCCESS,
        )


def validate_cache_config(cache_config: dict):
    if not cache_config:
        return

    if not isinstance(cache_config, dict):
        raise ValidationError("cache_config must be a JSON object.")

    allowed_keys = {
        "enabled",
        "ttl",
        "key",
        "tags",
        "vary",
    }

    unknown_keys = set(cache_config.keys()) - allowed_keys

    if unknown_keys:
        raise ValidationError(
            f"Unknown cache_config keys: {', '.join(sorted(unknown_keys))}"
        )

    if "enabled" in cache_config and not isinstance(cache_config["enabled"], bool):
        raise ValidationError("cache_config.enabled must be boolean.")

    if "ttl" in cache_config and not isinstance(cache_config["ttl"], int):
        raise ValidationError("cache_config.ttl must be integer.")

    if (
        "key" in cache_config
        and cache_config["key"] is not None
        and not isinstance(cache_config["key"], str)
    ):
        raise ValidationError("cache_config.key must be string or null.")

    if "tags" in cache_config:
        if not isinstance(cache_config["tags"], list):
            raise ValidationError("cache_config.tags must be a list.")

        for tag in cache_config["tags"]:
            if not isinstance(tag, str):
                raise ValidationError("Every cache_config tag must be string.")

    if "vary" in cache_config:
        if not isinstance(cache_config["vary"], list):
            raise ValidationError("cache_config.vary must be a list.")

        allowed_vary = {
            "theme",
            "user",
            "path",
            "query",
        }

        for vary_item in cache_config["vary"]:
            if not isinstance(vary_item, str):
                raise ValidationError("Every cache_config vary item must be string.")

            if vary_item not in allowed_vary:
                raise ValidationError(
                    f"Unsupported cache_config vary item: {vary_item}. "
                    f"Allowed: {', '.join(sorted(allowed_vary))}"
                )

def render_preview_iframe(url: str):
    return format_html(
        """
        <div style="border:1px solid #d1d5db; border-radius:8px; overflow:hidden; background:white;">
            <div style="
                padding:8px 12px;
                background:#f3f4f6;
                border-bottom:1px solid #d1d5db;
                font-size:13px;
                color:#374151;
            ">
                Preview:
                <a href="{0}" target="_blank" style="font-weight:600;">{0}</a>
            </div>
            <iframe
                src="{0}"
                style="
                    width:100%;
                    height:720px;
                    border:0;
                    display:block;
                    background:white;
                "
            ></iframe>
        </div>
        """,
        url,
    )

def render_status_badge(status: str):
    colors = {
        "draft": "#d97706",
        "published": "#16a34a",
        "archived": "#6b7280",
    }

    color = colors.get(status, "#6b7280")

    return format_html(
        '<span style="'
        'display:inline-block;'
        'padding:2px 8px;'
        'border-radius:999px;'
        'background:{};'
        'color:white;'
        'font-size:12px;'
        'font-weight:600;'
        '">{}</span>',
        color,
        status,
    )