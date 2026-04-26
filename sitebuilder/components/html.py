from django.utils.safestring import mark_safe
from htpy import div

from sitebuilder.components.utils import (
    build_htmx_attrs,
    merge_attrs,
    merge_component_attrs,
)


def Box(
    children=None,
    class_: str | None = None,
    attrs: dict | None = None,

    # HTMX patterns
    fragment: str | None = None,
    load_fragment: str | None = None,
    poll_fragment: str | None = None,
    poll_every: str = "5s",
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

    **extra_attrs,
):
    children = children or []

    htmx_attrs = build_htmx_attrs(
        fragment=fragment,
        load_fragment=load_fragment,
        poll_fragment=poll_fragment,
        poll_every=poll_every,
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

    return div(class_=class_ or "", **final_attrs)[children]


def HtmlBlock(
    html: str,
    class_: str | None = None,
    attrs: dict | None = None,
    **extra_attrs,
):
    final_attrs = merge_attrs(attrs, extra_attrs)

    return div(class_=class_ or "", **final_attrs)[
        mark_safe(html)
    ]


def OobBox(
    id: str,
    children=None,
    swap: str = "true",
    class_: str | None = None,
    attrs: dict | None = None,
    **extra_attrs,
):
    children = children or []

    final_attrs = merge_attrs(
        attrs,
        {
            **extra_attrs,
            "id": id,
            "hx-swap-oob": swap,
        },
    )

    return div(class_=class_ or "", **final_attrs)[children]