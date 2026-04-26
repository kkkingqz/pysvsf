from typing import assert_never

from htpy import Node
from htpy import Renderable
from htpy import button
from htpy import span
from htpy import with_children

from sitebuilder.uikit.vendor._styles import (
    BTN_BASE_CLASSES,
    BTN_ICON_LG_CLASSES,
    BTN_ICON_MD_CLASSES,
    BTN_ICON_SM_CLASSES,
    BTN_SIZE_LG_CLASSES,
    BTN_SIZE_MD_CLASSES,
    BTN_SIZE_SM_CLASSES,
    BTN_VARIANT_DESTRUCTIVE_CLASSES,
    BTN_VARIANT_GHOST_CLASSES,
    BTN_VARIANT_LINK_CLASSES,
    BTN_VARIANT_OUTLINE_CLASSES,
    BTN_VARIANT_PRIMARY_CLASSES,
    BTN_VARIANT_SECONDARY_CLASSES,
)
from sitebuilder.uikit.vendor._types import ButtonSize
from sitebuilder.uikit.vendor._types import ButtonType
from sitebuilder.uikit.vendor._types import ButtonVariant
from sitebuilder.uikit.vendor.icons import icon_spinner


@with_children
def button_component(
    children: Node,
    *,
    variant: ButtonVariant = "primary",
    size: ButtonSize = "md",
    loading: bool = False,
    disabled: bool = False,
    icon_only: bool = False,
    type: ButtonType = "button",
    class_: str | None = None,
    **attrs,
) -> Renderable:
    classes = [BTN_BASE_CLASSES]

    variant_classes: dict[ButtonVariant, str] = {
        "primary": BTN_VARIANT_PRIMARY_CLASSES,
        "secondary": BTN_VARIANT_SECONDARY_CLASSES,
        "destructive": BTN_VARIANT_DESTRUCTIVE_CLASSES,
        "outline": BTN_VARIANT_OUTLINE_CLASSES,
        "ghost": BTN_VARIANT_GHOST_CLASSES,
        "link": BTN_VARIANT_LINK_CLASSES,
        "danger": BTN_VARIANT_DESTRUCTIVE_CLASSES,
    }

    if variant in variant_classes:
        classes.append(variant_classes[variant])
    else:
        raise ValueError(f"Unsupported button variant: {variant}")

    if not icon_only:
        if size == "md":
            classes.append(BTN_SIZE_MD_CLASSES)
        elif size == "sm":
            classes.append(BTN_SIZE_SM_CLASSES)
        elif size == "lg":
            classes.append(BTN_SIZE_LG_CLASSES)
        else:
            assert_never(size)
    else:
        if size == "sm":
            classes.append(BTN_ICON_SM_CLASSES)
        elif size == "lg":
            classes.append(BTN_ICON_LG_CLASSES)
        elif size == "md":
            classes.append(BTN_ICON_MD_CLASSES)
        else:
            assert_never(size)

    if disabled or loading:
        attrs["disabled"] = "true"

    if class_:
        classes.append(class_)

    attrs["class_"] = " ".join(classes)
    attrs["type"] = type

    if loading:
        content = [
            icon_spinner(class_="h-4 w-4", aria_hidden="true"),
            span()[children],
        ]
    else:
        content = [children]

    return button(**attrs)[*content]