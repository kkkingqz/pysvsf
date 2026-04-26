from htpy import Node, Renderable, div, section as section_tag, with_children

from sitebuilder.uikit.vendor._styles import (
    SECTION_BASE_CLASSES,
    SECTION_CONTAINER_CLASSES,
    SECTION_NARROW_CLASSES,
    SECTION_PADDING_COMPACT_CLASSES,
    SECTION_PADDING_DEFAULT_CLASSES,
    SECTION_PADDING_LARGE_CLASSES,
    SECTION_WIDE_CLASSES,
)


@with_children
def section(
    children: Node,
    *,
    variant: str = "default",
    container: str | None = None,
    class_: str | None = None,
    inner_class: str | None = None,
    **attrs,
) -> Renderable:
    padding_classes = {
        "default": SECTION_PADDING_DEFAULT_CLASSES,
        "compact": SECTION_PADDING_COMPACT_CLASSES,
        "large": SECTION_PADDING_LARGE_CLASSES,
    }

    container_classes = {
        None: "",
        "default": SECTION_CONTAINER_CLASSES,
        "narrow": SECTION_NARROW_CLASSES,
        "wide": SECTION_WIDE_CLASSES,
    }

    outer_classes = [
        SECTION_BASE_CLASSES,
        padding_classes.get(variant, SECTION_PADDING_DEFAULT_CLASSES),
    ]

    if class_:
        outer_classes.append(class_)

    attrs["class_"] = " ".join(c for c in outer_classes if c)

    inner_classes = container_classes.get(container, "")

    if inner_class:
        inner_classes = f"{inner_classes} {inner_class}".strip()

    if inner_classes:
        return section_tag(**attrs)[
            div(class_=inner_classes)[children]
        ]

    return section_tag(**attrs)[children]