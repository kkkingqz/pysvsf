from __future__ import annotations

from collections.abc import Iterable

from htpy import Node, div, nav as nav_tag


def navbar(
    *,
    left: Node | Iterable[Node] | None = None,
    center: Node | Iterable[Node] | None = None,
    right: Node | Iterable[Node] | None = None,
    tag: str = "div",
    sticky: bool = True,
    outer_class: str | None = None,
    inner_class: str | None = None,
    container: bool = True,
    **attrs,
) -> Node:
    base_outer = (
        "navbar bg-base-100 shadow-sm sticky top-0 z-50"
        if sticky
        else "navbar bg-base-100 shadow-sm"
    )

    base_inner = "w-full flex items-center justify-between gap-2"

    if container:
        base_inner = f"{base_inner} max-w-7xl mx-auto px-4"

    outer_cls = (
        f"{base_outer} {outer_class}".strip()
        if outer_class
        else base_outer
    )

    inner_cls = (
        f"{base_inner} {inner_class}".strip()
        if inner_class
        else base_inner
    )

    outer = nav_tag if tag == "nav" else div

    inner_content: list[Node] = []

    if left:
        inner_content.append(div(class_="flex items-center gap-2")[left])

    if center:
        inner_content.append(
            div(class_="flex-1 flex items-center justify-center")[center]
        )
    else:
        inner_content.append(div(class_="flex-1"))

    if right:
        inner_content.append(div(class_="flex items-center gap-2")[right])

    return outer(class_=outer_cls, **attrs)[
        div(class_=inner_cls)[inner_content]
    ]