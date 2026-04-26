from sitebuilder.components.utils import merge_attrs
from sitebuilder.uikit.vendor.button import button_component


def _map_variant(variant: str) -> str:
    variants = {
        "primary": "primary",
        "secondary": "secondary",
        "success": "primary",
        "warning": "outline",
        "error": "destructive",
        "danger": "destructive",
        "destructive": "destructive",
        "ghost": "ghost",
        "outline": "outline",
        "link": "link",
    }

    return variants.get(variant, "primary")


def UIKitButton(
    label: str,
    variant: str = "primary",
    href: str | None = None,
    size: str = "md",
    loading: bool = False,
    disabled: bool = False,
    icon_only: bool = False,
    type: str = "button",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    final_attrs = merge_attrs(attrs, extra_attrs)
    mapped_variant = _map_variant(variant)

    # vendored button_component рендерит <button>, не <a>.
    # Поэтому ссылки пока отдаём fallback-кнопке.
    if href:
        from sitebuilder.components.buttons import _FallbackButton

        return _FallbackButton(
            label=label,
            variant=variant,
            href=href,
            class_=class_,
            attrs=final_attrs,
            theme=theme,
        )

    return button_component(
        variant=mapped_variant,
        size=size,
        loading=loading,
        disabled=disabled,
        icon_only=icon_only,
        type=type,
        class_=class_,
        **final_attrs,
    )[label]