from sitebuilder.components.utils import merge_attrs
from sitebuilder.uikit.vendor.alert import alert as alert_component
from sitebuilder.uikit.vendor.badge import badge as badge_component
from sitebuilder.uikit.vendor.card import card as card_component


def _map_badge_variant(variant: str) -> str:
    variants = {
        "neutral": "secondary",
        "primary": "primary",
        "secondary": "secondary",
        "accent": "primary",
        "success": "primary",
        "warning": "outline",
        "error": "destructive",
        "danger": "destructive",
        "destructive": "destructive",
        "outline": "outline",
    }

    return variants.get(variant, "primary")


def _map_alert_variant(variant: str) -> str:
    variants = {
        "info": "info",
        "success": "success",
        "warning": "warning",
        "error": "destructive",
        "danger": "destructive",
        "destructive": "destructive",
        "default": "default",
    }

    return variants.get(variant, "default")


def UIKitCard(
    title: str | None = None,
    text: str | None = None,
    children=None,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    body_attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    children = children or []
    final_attrs = merge_attrs(attrs, extra_attrs)

    variant_class = {
        "default": None,
        "compact": "card-compact",
        "bordered": "border border-base-300",
    }.get(variant)

    if class_ and variant_class:
        final_class = f"{variant_class} {class_}"
    elif class_:
        final_class = class_
    else:
        final_class = variant_class

    return card_component(
        title=title,
        description=text,
        class_=final_class,
        **final_attrs,
    )[children]


def UIKitAlert(
    text: str,
    variant: str = "info",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    final_attrs = merge_attrs(attrs, extra_attrs)

    return alert_component(
        title=text,
        variant=_map_alert_variant(variant),
        class_=class_,
        **final_attrs,
    )


def UIKitBadge(
    text: str,
    variant: str = "neutral",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    final_attrs = merge_attrs(attrs, extra_attrs)

    return badge_component(
        variant=_map_badge_variant(variant),
        class_=class_,
        **final_attrs,
    )[text]