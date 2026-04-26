from django.conf import settings


def use_htpy_uikit() -> bool:
    return getattr(settings, "SITEBUILDER_USE_HTPY_UIKIT", False)