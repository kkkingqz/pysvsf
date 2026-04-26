from htpy import a, button

from sitebuilder.components.utils import (
    build_htmx_attrs,
    merge_component_attrs,
    resolve_theme_class,
)


def Button(
    label: str,
    variant: str = "primary",
    href: str | None = None,
    class_: str | None = None,
    attrs: dict | None = None,

    # HTMX patterns
    fragment: str | None = None,
    hx_get_url: str | None = None,
    hx_post_url: str | None = None,
    target: str | None = None,
    swap: str = "innerHTML",
    trigger: str | None = None,
    indicator: str | None = None,
    push_url: bool | str | None = None,
    include: str | None = None,
    confirm: str | None = None,
    disabled_elt: str | None = None,

    theme=None,
    **extra_attrs,
):
    fallback_classes = {
        "primary": "btn btn-primary",
        "secondary": "btn btn-secondary",
        "success": "btn btn-success",
        "warning": "btn btn-warning",
        "error": "btn btn-error",
        "ghost": "btn btn-ghost",
        "outline": "btn btn-outline",
    }

    fallback = fallback_classes.get(variant, fallback_classes["primary"])

    class_name = resolve_theme_class(
        theme=theme,
        key=f"button.{variant}",
        fallback=fallback,
        class_=class_,
    )

    htmx_attrs = build_htmx_attrs(
        fragment=fragment,
        hx_get_url=hx_get_url,
        hx_post_url=hx_post_url,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        push_url=push_url,
        include=include,
        confirm=confirm,
        disabled_elt=disabled_elt,
    )

    final_attrs = merge_component_attrs(
        attrs=attrs,
        htmx_attrs=htmx_attrs,
        extra_attrs=extra_attrs,
    )

    if href:
        return a(href=href, class_=class_name, **final_attrs)[label]

    return button(class_=class_name, **final_attrs)[label]