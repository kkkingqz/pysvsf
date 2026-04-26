from sitebuilder.htmx import (
    hx_attrs,
    hx_get,
    hx_get_fragment,
    hx_load_fragment,
    hx_poll_fragment,
    hx_post,
)


def merge_attrs(
    attrs: dict | None = None,
    extra_attrs: dict | None = None,
) -> dict:
    attrs = attrs or {}
    extra_attrs = extra_attrs or {}

    return {
        **attrs,
        **extra_attrs,
    }


def merge_component_attrs(
    attrs: dict | None = None,
    extra_attrs: dict | None = None,
    htmx_attrs: dict | None = None,
) -> dict:
    return hx_attrs(
        attrs or {},
        htmx_attrs or {},
        extra_attrs or {},
    )


def resolve_theme_class(
    *,
    theme,
    key: str,
    fallback: str,
    class_: str | None = None,
) -> str:
    if class_:
        return class_

    if theme:
        return theme.get(key, fallback)

    return fallback


def build_htmx_attrs(
    *,
    hx_get_url: str | None = None,
    hx_post_url: str | None = None,
    fragment: str | None = None,
    load_fragment: str | None = None,
    poll_fragment: str | None = None,
    poll_every: str = "5s",
    target: str | None = None,
    swap: str = "innerHTML",
    trigger: str | None = None,
    indicator: str | None = None,
    push_url: bool | str | None = None,
    include: str | None = None,
    confirm: str | None = None,
    disabled_elt: str | None = None,
) -> dict:
    """
    Единый helper для HTMX-паттернов внутри существующих компонентов.

    Приоритет:
    1. load_fragment
    2. poll_fragment
    3. fragment
    4. hx_get_url
    5. hx_post_url
    """

    if load_fragment:
        return hx_load_fragment(
            load_fragment,
            target=target or "this",
            swap=swap,
            indicator=indicator,
        )

    if poll_fragment:
        return hx_poll_fragment(
            poll_fragment,
            target=target or "this",
            every=poll_every,
            swap=swap,
            indicator=indicator,
        )

    if fragment:
        return hx_get_fragment(
            fragment,
            target=target or "this",
            swap=swap,
            trigger=trigger,
            indicator=indicator,
            push_url=push_url,
        )

    if hx_get_url:
        return hx_get(
            hx_get_url,
            target=target,
            swap=swap,
            trigger=trigger,
            indicator=indicator,
            push_url=push_url,
            include=include,
            confirm=confirm,
            disabled_elt=disabled_elt,
        )

    if hx_post_url:
        return hx_post(
            hx_post_url,
            target=target,
            swap=swap,
            trigger=trigger,
            indicator=indicator,
            include=include,
            confirm=confirm,
            disabled_elt=disabled_elt,
        )

    return {}