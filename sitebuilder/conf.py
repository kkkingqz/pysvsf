from django.conf import settings


def get_setting(name: str, default=None):
    return getattr(settings, name, default)


def is_cache_enabled() -> bool:
    return get_setting("SITEBUILDER_CACHE_ENABLED", True)


def is_fragment_cache_enabled() -> bool:
    return (
        is_cache_enabled()
        and get_setting("SITEBUILDER_FRAGMENT_CACHE_ENABLED", True)
    )


def is_component_cache_enabled() -> bool:
    return (
        is_cache_enabled()
        and get_setting("SITEBUILDER_COMPONENT_CACHE_ENABLED", True)
    )


def is_page_cache_enabled() -> bool:
    return (
        is_cache_enabled()
        and get_setting("SITEBUILDER_PAGE_CACHE_ENABLED", True)
    )


def is_cache_debug_headers_enabled() -> bool:
    return get_setting("SITEBUILDER_CACHE_DEBUG_HEADERS", False)