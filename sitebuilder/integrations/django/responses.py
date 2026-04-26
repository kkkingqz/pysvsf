from django.http import HttpResponse

from sitebuilder.conf import is_cache_debug_headers_enabled


class SiteBuilderHtmlResponse(HttpResponse):
    def __init__(self, document, *args, **kwargs):
        kwargs.setdefault("content_type", "text/html; charset=utf-8")
        super().__init__(str(document), *args, **kwargs)

        self._apply_cache_headers(document, prefix="Page")

    def _apply_cache_headers(self, rendered, prefix: str):
        if not is_cache_debug_headers_enabled():
            return

        cache_enabled = getattr(rendered, "cache_enabled", None)
        cache_hit = getattr(rendered, "cache_hit", None)
        cache_key = getattr(rendered, "cache_key", None)

        if cache_enabled is not None:
            self[f"X-SiteBuilder-{prefix}-Cache-Enabled"] = (
                "true" if cache_enabled else "false"
            )

        if cache_hit is not None:
            self[f"X-SiteBuilder-{prefix}-Cache"] = (
                "HIT" if cache_hit else "MISS"
            )

        if cache_key:
            self[f"X-SiteBuilder-{prefix}-Cache-Key"] = cache_key


class SiteBuilderFragmentResponse(HttpResponse):
    def __init__(self, fragment, *args, **kwargs):
        kwargs.setdefault("content_type", "text/html; charset=utf-8")
        super().__init__(str(fragment), *args, **kwargs)

        self._apply_cache_headers(fragment, prefix="Fragment")

    def _apply_cache_headers(self, rendered, prefix: str):
        if not is_cache_debug_headers_enabled():
            return

        cache_enabled = getattr(rendered, "cache_enabled", None)
        cache_hit = getattr(rendered, "cache_hit", None)
        cache_key = getattr(rendered, "cache_key", None)

        if cache_enabled is not None:
            self[f"X-SiteBuilder-{prefix}-Cache-Enabled"] = (
                "true" if cache_enabled else "false"
            )

        if cache_hit is not None:
            self[f"X-SiteBuilder-{prefix}-Cache"] = (
                "HIT" if cache_hit else "MISS"
            )

        if cache_key:
            self[f"X-SiteBuilder-{prefix}-Cache-Key"] = cache_key