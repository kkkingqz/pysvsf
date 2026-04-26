from sitebuilder.htmx.attrs import hx_get, hx_load, hx_poll


def fragment_url(name: str) -> str:
    normalized = name.strip("/")

    return f"/_sb/fragments/{normalized}/"


def hx_get_fragment(
    name: str,
    target: str,
    swap: str = "innerHTML",
    trigger: str | None = None,
    indicator: str | None = None,
    push_url: bool | str | None = None,
    **extra,
) -> dict:
    return hx_get(
        fragment_url(name),
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        push_url=push_url,
        **extra,
    )


def hx_load_fragment(
    name: str,
    target: str,
    swap: str = "innerHTML",
    indicator: str | None = None,
    **extra,
) -> dict:
    return hx_load(
        fragment_url(name),
        target=target,
        swap=swap,
        indicator=indicator,
        **extra,
    )


def hx_poll_fragment(
    name: str,
    target: str,
    every: str = "5s",
    swap: str = "innerHTML",
    indicator: str | None = None,
    **extra,
) -> dict:
    return hx_poll(
        fragment_url(name),
        every=every,
        target=target,
        swap=swap,
        indicator=indicator,
        **extra,
    )