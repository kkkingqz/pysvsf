def hx_attrs(*attr_groups: dict | None, **extra_attrs) -> dict:
    merged = {}

    for group in attr_groups:
        if group:
            merged.update(group)

    merged.update(extra_attrs)

    return merged


def hx_get(
    url: str,
    target: str | None = None,
    swap: str | None = None,
    trigger: str | None = None,
    indicator: str | None = None,
    push_url: bool | str | None = None,
    replace_url: bool | str | None = None,
    select: str | None = None,
    select_oob: str | None = None,
    include: str | None = None,
    vals: str | None = None,
    confirm: str | None = None,
    sync: str | None = None,
    disabled_elt: str | None = None,
    **extra,
) -> dict:
    attrs = {"hx-get": url}

    _apply_common_hx_attrs(
        attrs,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        push_url=push_url,
        replace_url=replace_url,
        select=select,
        select_oob=select_oob,
        include=include,
        vals=vals,
        confirm=confirm,
        sync=sync,
        disabled_elt=disabled_elt,
    )

    attrs.update(extra)
    return attrs


def hx_post(
    url: str,
    target: str | None = None,
    swap: str | None = None,
    trigger: str | None = None,
    indicator: str | None = None,
    select: str | None = None,
    select_oob: str | None = None,
    include: str | None = None,
    vals: str | None = None,
    confirm: str | None = None,
    sync: str | None = None,
    disabled_elt: str | None = None,
    **extra,
) -> dict:
    attrs = {"hx-post": url}

    _apply_common_hx_attrs(
        attrs,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        select=select,
        select_oob=select_oob,
        include=include,
        vals=vals,
        confirm=confirm,
        sync=sync,
        disabled_elt=disabled_elt,
    )

    attrs.update(extra)
    return attrs


def hx_put(
    url: str,
    target: str | None = None,
    swap: str | None = None,
    trigger: str | None = None,
    indicator: str | None = None,
    include: str | None = None,
    vals: str | None = None,
    confirm: str | None = None,
    sync: str | None = None,
    disabled_elt: str | None = None,
    **extra,
) -> dict:
    attrs = {"hx-put": url}

    _apply_common_hx_attrs(
        attrs,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        include=include,
        vals=vals,
        confirm=confirm,
        sync=sync,
        disabled_elt=disabled_elt,
    )

    attrs.update(extra)
    return attrs


def hx_patch(
    url: str,
    target: str | None = None,
    swap: str | None = None,
    trigger: str | None = None,
    indicator: str | None = None,
    include: str | None = None,
    vals: str | None = None,
    confirm: str | None = None,
    sync: str | None = None,
    disabled_elt: str | None = None,
    **extra,
) -> dict:
    attrs = {"hx-patch": url}

    _apply_common_hx_attrs(
        attrs,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        include=include,
        vals=vals,
        confirm=confirm,
        sync=sync,
        disabled_elt=disabled_elt,
    )

    attrs.update(extra)
    return attrs


def hx_delete(
    url: str,
    target: str | None = None,
    swap: str | None = None,
    trigger: str | None = None,
    indicator: str | None = None,
    confirm: str | None = None,
    sync: str | None = None,
    disabled_elt: str | None = None,
    **extra,
) -> dict:
    attrs = {"hx-delete": url}

    _apply_common_hx_attrs(
        attrs,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        confirm=confirm,
        sync=sync,
        disabled_elt=disabled_elt,
    )

    attrs.update(extra)
    return attrs


def hx_trigger(trigger: str) -> dict:
    return {"hx-trigger": trigger}


def hx_target(target: str) -> dict:
    return {"hx-target": target}


def hx_swap(swap: str) -> dict:
    return {"hx-swap": swap}


def hx_indicator(selector: str) -> dict:
    return {"hx-indicator": selector}


def hx_confirm(message: str) -> dict:
    return {"hx-confirm": message}


def hx_include(selector: str) -> dict:
    return {"hx-include": selector}


def hx_select(selector: str) -> dict:
    return {"hx-select": selector}


def hx_select_oob(selector: str) -> dict:
    return {"hx-select-oob": selector}


def hx_push_url(value: bool | str = True) -> dict:
    return {"hx-push-url": _bool_or_string(value)}


def hx_replace_url(value: bool | str = True) -> dict:
    return {"hx-replace-url": _bool_or_string(value)}


def hx_boost(value: bool = True) -> dict:
    return {"hx-boost": _bool(value)}


def hx_sync(value: str) -> dict:
    return {"hx-sync": value}


def hx_disabled_elt(selector: str) -> dict:
    return {"hx-disabled-elt": selector}


def hx_on(event: str, code: str) -> dict:
    return {f"hx-on:{event}": code}


def hx_poll(
    url: str,
    every: str = "5s",
    target: str | None = None,
    swap: str = "innerHTML",
    indicator: str | None = None,
) -> dict:
    return hx_get(
        url,
        trigger=f"every {every}",
        target=target,
        swap=swap,
        indicator=indicator,
    )


def hx_load(
    url: str,
    target: str | None = None,
    swap: str = "innerHTML",
    indicator: str | None = None,
) -> dict:
    return hx_get(
        url,
        trigger="load",
        target=target,
        swap=swap,
        indicator=indicator,
    )


def _apply_common_hx_attrs(
    attrs: dict,
    *,
    target: str | None = None,
    swap: str | None = None,
    trigger: str | None = None,
    indicator: str | None = None,
    push_url: bool | str | None = None,
    replace_url: bool | str | None = None,
    select: str | None = None,
    select_oob: str | None = None,
    include: str | None = None,
    vals: str | None = None,
    confirm: str | None = None,
    sync: str | None = None,
    disabled_elt: str | None = None,
):
    if target:
        attrs["hx-target"] = target

    if swap:
        attrs["hx-swap"] = swap

    if trigger:
        attrs["hx-trigger"] = trigger

    if indicator:
        attrs["hx-indicator"] = indicator

    if push_url is not None:
        attrs["hx-push-url"] = _bool_or_string(push_url)

    if replace_url is not None:
        attrs["hx-replace-url"] = _bool_or_string(replace_url)

    if select:
        attrs["hx-select"] = select

    if select_oob:
        attrs["hx-select-oob"] = select_oob

    if include:
        attrs["hx-include"] = include

    if vals:
        attrs["hx-vals"] = vals

    if confirm:
        attrs["hx-confirm"] = confirm

    if sync:
        attrs["hx-sync"] = sync

    if disabled_elt:
        attrs["hx-disabled-elt"] = disabled_elt


def _bool(value: bool) -> str:
    return "true" if value else "false"


def _bool_or_string(value: bool | str) -> str:
    if isinstance(value, bool):
        return _bool(value)

    return value