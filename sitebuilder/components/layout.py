from htpy import div, section

from sitebuilder.components.utils import (
    build_htmx_attrs,
    merge_component_attrs,
    resolve_theme_class,
)


def Container(
    children=None,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,

    # HTMX patterns
    load_fragment: str | None = None,
    poll_fragment: str | None = None,
    poll_every: str = "5s",
    hx_get_url: str | None = None,
    target: str | None = None,
    swap: str = "innerHTML",
    indicator: str | None = None,

    theme=None,
    **extra_attrs,
):
    children = children or []

    classes = resolve_theme_class(
        theme=theme,
        key=f"container.{variant}",
        fallback="container mx-auto px-4",
        class_=class_,
    )

    htmx_attrs = build_htmx_attrs(
        load_fragment=load_fragment,
        poll_fragment=poll_fragment,
        poll_every=poll_every,
        hx_get_url=hx_get_url,
        target=target,
        swap=swap,
        indicator=indicator,
    )

    final_attrs = merge_component_attrs(
        attrs=attrs,
        htmx_attrs=htmx_attrs,
        extra_attrs=extra_attrs,
    )

    return div(class_=classes, **final_attrs)[children]


def Section(
    children=None,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,

    # HTMX patterns
    load_fragment: str | None = None,
    poll_fragment: str | None = None,
    poll_every: str = "5s",
    hx_get_url: str | None = None,
    target: str | None = None,
    swap: str = "innerHTML",
    indicator: str | None = None,

    theme=None,
    **extra_attrs,
):
    children = children or []

    classes = resolve_theme_class(
        theme=theme,
        key=f"section.{variant}",
        fallback="py-12",
        class_=class_,
    )

    htmx_attrs = build_htmx_attrs(
        load_fragment=load_fragment,
        poll_fragment=poll_fragment,
        poll_every=poll_every,
        hx_get_url=hx_get_url,
        target=target,
        swap=swap,
        indicator=indicator,
    )

    final_attrs = merge_component_attrs(
        attrs=attrs,
        htmx_attrs=htmx_attrs,
        extra_attrs=extra_attrs,
    )

    return section(class_=classes, **final_attrs)[children]


def Grid(
    children=None,
    columns: int = 3,
    gap: str = "gap-6",
    class_: str | None = None,
    attrs: dict | None = None,

    # HTMX patterns
    load_fragment: str | None = None,
    poll_fragment: str | None = None,
    poll_every: str = "5s",
    hx_get_url: str | None = None,
    target: str | None = None,
    swap: str = "innerHTML",
    indicator: str | None = None,

    theme=None,
    **extra_attrs,
):
    children = children or []

    fallback = {
        1: "grid grid-cols-1",
        2: "grid grid-cols-1 md:grid-cols-2",
        3: "grid grid-cols-1 md:grid-cols-3",
        4: "grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4",
    }

    if class_:
        classes = class_
    else:
        grid_class = fallback.get(columns, fallback[3])
        classes = f"{grid_class} {gap}"

    htmx_attrs = build_htmx_attrs(
        load_fragment=load_fragment,
        poll_fragment=poll_fragment,
        poll_every=poll_every,
        hx_get_url=hx_get_url,
        target=target,
        swap=swap,
        indicator=indicator,
    )

    final_attrs = merge_component_attrs(
        attrs=attrs,
        htmx_attrs=htmx_attrs,
        extra_attrs=extra_attrs,
    )

    return div(class_=classes, **final_attrs)[children]