from htpy import div, input, label

from sitebuilder.components.utils import merge_attrs, resolve_theme_class


def Modal(
    id: str,
    title: str | None = None,
    children=None,
    close_text: str = "Закрыть",
    variant: str = "default",
    class_: str | None = None,
    box_class: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    children = children or []

    modal_class = resolve_theme_class(
        theme=theme,
        key=f"modal.{variant}",
        fallback="modal",
        class_=class_,
    )

    resolved_box_class = box_class or (
        theme.get("modal.box", "modal-box") if theme else "modal-box"
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    content = []

    if title:
        content.append(
            div(class_="text-lg font-bold mb-4")[title]
        )

    content.extend(children)

    content.append(
        div(class_="modal-action")[
            label(for_=id, class_="btn")[close_text]
        ]
    )

    return div[
        input(
            type="checkbox",
            id=id,
            class_="modal-toggle",
        ),
        div(class_=modal_class, role="dialog", **final_attrs)[
            div(class_=resolved_box_class)[
                content
            ],
            label(class_="modal-backdrop", for_=id)["Close"],
        ],
    ]


def ModalOpenButton(
    modal_id: str,
    label_text: str = "Открыть",
    variant: str = "primary",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    fallback = {
        "primary": "btn btn-primary",
        "secondary": "btn btn-secondary",
        "ghost": "btn btn-ghost",
        "outline": "btn btn-outline",
    }.get(variant, "btn btn-primary")

    classes = resolve_theme_class(
        theme=theme,
        key=f"button.{variant}",
        fallback=fallback,
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return label(
        for_=modal_id,
        class_=classes,
        **final_attrs,
    )[label_text]