from sitebuilder.components.layout import (
    _FallbackContainer,
    _FallbackGrid,
)
from sitebuilder.components.utils import merge_attrs
from sitebuilder.uikit.vendor.section import section as section_component


def UIKitContainer(
    children=None,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    return _FallbackContainer(
        children=children,
        variant=variant,
        class_=class_,
        attrs=merge_attrs(attrs, extra_attrs),
        theme=theme,
    )


def UIKitSection(
    children=None,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    children = children or []
    final_attrs = merge_attrs(attrs, extra_attrs)

    return section_component(
        variant=variant,
        container=None,
        class_=class_,
        **final_attrs,
    )[children]


def UIKitGrid(
    children=None,
    columns: int = 3,
    gap: str = "gap-6",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    return _FallbackGrid(
        children=children,
        columns=columns,
        gap=gap,
        class_=class_,
        attrs=merge_attrs(attrs, extra_attrs),
        theme=theme,
    )