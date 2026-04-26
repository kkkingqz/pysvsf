from htpy import div, h1, h2, h3, h4, h5, h6, p

from sitebuilder.components.utils import merge_attrs, resolve_theme_class


def Heading(
    text: str,
    level: int = 1,
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    fallback_classes = {
        1: "text-4xl font-bold",
        2: "text-3xl font-bold",
        3: "text-2xl font-semibold",
        4: "text-xl font-semibold",
        5: "text-lg font-semibold",
        6: "text-base font-semibold",
    }

    fallback = fallback_classes.get(level, fallback_classes[1])

    classes = resolve_theme_class(
        theme=theme,
        key=f"typography.heading.h{level}",
        fallback=fallback,
        class_=class_,
    )

    tags = {
        1: h1,
        2: h2,
        3: h3,
        4: h4,
        5: h5,
        6: h6,
    }

    tag = tags.get(level, h1)
    final_attrs = merge_attrs(attrs, extra_attrs)

    return tag(class_=classes, **final_attrs)[text]


def Text(
    text: str,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"typography.text.{variant}",
        fallback="text-lg",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return p(class_=classes, **final_attrs)[text]


def Stack(
    children=None,
    gap: str | None = None,
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    children = children or []

    if class_:
        classes = class_
    elif gap:
        classes = gap
    elif theme:
        classes = theme.get("layout.stack.default", "space-y-6")
    else:
        classes = "space-y-6"

    final_attrs = merge_attrs(attrs, extra_attrs)

    return div(class_=classes, **final_attrs)[children]