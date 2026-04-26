from htpy import Node, Renderable, a, span, with_children

from sitebuilder.uikit.vendor._styles import (
    BADGE_BASE_CLASSES,
    BADGE_VARIANT_DESTRUCTIVE_CLASSES,
    BADGE_VARIANT_OUTLINE_CLASSES,
    BADGE_VARIANT_PRIMARY_CLASSES,
    BADGE_VARIANT_SECONDARY_CLASSES,
)
from sitebuilder.uikit.vendor._types import BadgeStatus, BadgeVariant
from sitebuilder.uikit.vendor.icons import icon_arrow_right


def _compute_badge_classes(
    variant: BadgeVariant,
    extra: str | None = None,
) -> str:
    variant_classes: dict[BadgeVariant, str] = {
        "primary": BADGE_VARIANT_PRIMARY_CLASSES,
        "secondary": BADGE_VARIANT_SECONDARY_CLASSES,
        "destructive": BADGE_VARIANT_DESTRUCTIVE_CLASSES,
        "outline": BADGE_VARIANT_OUTLINE_CLASSES,
    }

    var = variant_classes.get(variant, BADGE_VARIANT_PRIMARY_CLASSES)
    parts = [BADGE_BASE_CLASSES, var]

    if extra:
        parts.append(extra)

    return " ".join(parts)


@with_children
def badge(
    children: Node,
    *,
    variant: BadgeVariant = "primary",
    class_: str | None = None,
    left_icon: Renderable | None = None,
    right_icon: Renderable | None = None,
    **attrs,
) -> Renderable:
    attrs["class_"] = _compute_badge_classes(variant, class_)

    content = [left_icon, children, right_icon]

    return span(**attrs)[*(c for c in content if c)]


def badge_status(
    status: BadgeStatus,
    **kwargs,
) -> Renderable:
    status_variants: dict[BadgeStatus, BadgeVariant] = {
        "active": "primary",
        "inactive": "secondary",
        "pending": "outline",
        "error": "destructive",
        "success": "primary",
        "failed": "destructive",
        "processing": "outline",
        "completed": "primary",
    }

    variant = status_variants.get(status, "primary")

    return badge(variant=variant, **kwargs)[status.title()]


def badge_count(
    count: int,
    *,
    cap: int = 20,
    variant: BadgeVariant = "primary",
    class_: str | None = None,
    **kwargs,
) -> Renderable:
    display = str(count if count < cap else f"{cap}+")
    counter_classes = "rounded-full h-6 px-2 min-w-6 flex items-center justify-center"
    merged_class = f"{counter_classes} {class_}" if class_ else counter_classes

    return badge(variant=variant, class_=merged_class, **kwargs)[display]


def badge_link(
    children: Node,
    *,
    href: str = "#",
    right_icon: Renderable | None = None,
    class_: str | None = None,
    new_tab: bool = True,
    **attrs,
) -> Renderable:
    if right_icon is None:
        right_icon = icon_arrow_right()

    classes = f"{BADGE_BASE_CLASSES} {BADGE_VARIANT_OUTLINE_CLASSES}"

    if class_:
        classes = f"{classes} {class_}"

    attrs["class_"] = classes
    attrs["href"] = href

    if new_tab:
        attrs["target"] = "_blank"

    content = [children]

    if right_icon:
        content.append(right_icon)

    return a(**attrs)[*content]