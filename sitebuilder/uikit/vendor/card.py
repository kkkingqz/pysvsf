from htpy import Node, Renderable, div, h2, p
from htpy import with_children

from sitebuilder.uikit.vendor._styles import CARD_BASE_CLASSES


@with_children
def card(
    children: Node,
    *,
    title: str | None = None,
    description: str | None = None,
    action: Node | None = None,
    footer_content: Node | None = None,
    class_: str | None = None,
    header_class: str | None = None,
    section_class: str | None = None,
    footer_class: str | None = None,
    bordered_header: bool = False,
    bordered_footer: bool = False,
    **attrs,
) -> Renderable:
    classes = [CARD_BASE_CLASSES]

    if class_:
        classes.append(class_)

    attrs["class_"] = " ".join(classes)

    body_children: list[Renderable] = []

    if title or description or action:
        header_children: list[Renderable] = []

        if title:
            header_children.append(
                h2(class_="card-title")[title]
            )

        if description:
            header_children.append(
                p(class_="opacity-80")[description]
            )

        if action:
            header_children.append(action)

        body_children.extend(header_children)

    body_children.append(children)

    if footer_content is not None:
        body_children.append(
            div(class_=footer_class or "card-actions justify-end")[
                footer_content
            ]
        )

    return div(**attrs)[
        div(class_="card-body")[
            body_children
        ]
    ]