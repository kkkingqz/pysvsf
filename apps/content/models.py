from django.db import models


class SitePage(models.Model):
    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_ARCHIVED = "archived"

    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_PUBLISHED, "Published"),
        (STATUS_ARCHIVED, "Archived"),
    ]

    slug = models.SlugField(
        max_length=255,
        unique=True,
        db_index=True,
    )

    title = models.CharField(
        max_length=255,
    )

    layout = models.CharField(
        max_length=100,
        default="base",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_DRAFT,
        db_index=True,
    )

    schema = models.JSONField(
        default=dict,
        blank=True,
    )

    meta = models.JSONField(
        default=dict,
        blank=True,
    )

    cache_config = models.JSONField(
        default=dict,
        blank=True,
    )

    current_version = models.ForeignKey(
        "content.SitePageVersion",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    published_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["slug"]

    def __str__(self):
        return f"{self.slug} ({self.status})"


class SitePageVersion(models.Model):
    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_ARCHIVED = "archived"

    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_PUBLISHED, "Published"),
        (STATUS_ARCHIVED, "Archived"),
    ]

    page = models.ForeignKey(
        SitePage,
        on_delete=models.CASCADE,
        related_name="versions",
    )

    version = models.PositiveIntegerField()

    title = models.CharField(
        max_length=255,
    )

    layout = models.CharField(
        max_length=100,
        default="base",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_DRAFT,
        db_index=True,
    )

    schema = models.JSONField(
        default=dict,
        blank=True,
    )

    meta = models.JSONField(
        default=dict,
        blank=True,
    )

    cache_config = models.JSONField(
        default=dict,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    published_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["page", "-version"]
        unique_together = [
            ("page", "version"),
        ]
        indexes = [
            models.Index(fields=["page", "status"]),
            models.Index(fields=["page", "-version"]),
        ]

    def __str__(self):
        return f"{self.page.slug} v{self.version} ({self.status})"