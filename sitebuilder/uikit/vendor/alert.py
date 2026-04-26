from htpy import Renderable, div, span

from sitebuilder.uikit.vendor._styles import (
    ALERT_BASE_CLASSES,
    ALERT_DESTRUCTIVE_CLASSES,
    ALERT_INFO_CLASSES,
    ALERT_SUCCESS_CLASSES,
    ALERT_WARNING_CLASSES,
)
from sitebuilder.uikit.vendor._types import AlertVariant
from sitebuilder.uikit.vendor.icons import (
    icon_circle_alert,
    icon_circle_check,
    icon_info,
)


def alert(
    *,
    title: str,
    description: str | None = None,
    variant: AlertVariant = "default",
    show_icon: bool = True,
    icon: Renderable | None = None,
    target_id: str | None = None,
    class_: str | None = None,
    **attrs,
) -> Renderable:
    variant_classes = {
        "default": ALERT_INFO_CLASSES,
        "info": ALERT_INFO_CLASSES,
        "success": ALERT_SUCCESS_CLASSES,
        "destructive": ALERT_DESTRUCTIVE_CLASSES,
        "warning": ALERT_WARNING_CLASSES,
    }

    classes = [
        ALERT_BASE_CLASSES,
        variant_classes.get(variant, ALERT_INFO_CLASSES),
    ]

    if class_:
        classes.append(class_)

    root_attrs: dict[str, str] = {
        "class_": " ".join(classes),
        "role": "alert",
    }

    root_attrs.update(attrs)

    if target_id:
        root_attrs.update(
            {
                "id": target_id,
                "hx-swap-oob": "true",
                "hx-swap": "transition:true",
            }
        )

    chosen_icon: Renderable | None = None

    if icon is not None:
        chosen_icon = icon
    elif show_icon:
        if variant == "destructive":
            chosen_icon = icon_circle_alert()
        elif variant == "success":
            chosen_icon = icon_circle_check()
        else:
            chosen_icon = icon_info()

    content = []

    if chosen_icon is not None:
        content.append(chosen_icon)

    text_content = [span(class_="font-semibold")[title]]

    if description:
        text_content.append(
            div(class_="text-sm opacity-80")[description]
        )

    content.append(div[text_content])

    return div(**root_attrs)[content]