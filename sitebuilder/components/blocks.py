from htpy import div, h2, p, span

from sitebuilder.components.utils import (
    build_htmx_attrs,
    merge_attrs,
    merge_component_attrs,
    resolve_theme_class,
)


def Card(
    title: str | None = None,
    text: str | None = None,
    children=None,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    body_attrs: dict | None = None,

    # HTMX patterns for card body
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
        key=f"card.{variant}",
        fallback="card bg-base-100 shadow-xl",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    htmx_attrs = build_htmx_attrs(
        load_fragment=load_fragment,
        poll_fragment=poll_fragment,
        poll_every=poll_every,
        hx_get_url=hx_get_url,
        target=target,
        swap=swap,
        indicator=indicator,
    )

    final_body_attrs = merge_component_attrs(
        attrs=body_attrs,
        htmx_attrs=htmx_attrs,
    )

    content = []

    if title:
        content.append(h2(class_="card-title")[title])

    if text:
        content.append(p[text])

    if children:
        content.extend(children)

    return div(class_=classes, **final_attrs)[
        div(class_="card-body", **final_body_attrs)[
            content
        ]
    ]


def Alert(
    text: str,
    variant: str = "info",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"alert.{variant}",
        fallback="alert alert-info",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return div(class_=classes, **final_attrs)[
        span[text]
    ]


def Badge(
    text: str,
    variant: str = "neutral",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"badge.{variant}",
        fallback="badge",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return span(class_=classes, **final_attrs)[text]