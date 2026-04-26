from htpy import a, div

from sitebuilder.components.navigation import _FallbackFooter
from sitebuilder.components.utils import merge_attrs
from sitebuilder.uikit.vendor.navbar import navbar as navbar_component


def UIKitNavbar(
    brand: str = "pysvsf",
    items: list[dict] | None = None,
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    items = items or []
    final_attrs = merge_attrs(attrs, extra_attrs)

    left = a(href="/", class_="btn btn-ghost text-xl")[brand]

    center = div(class_="menu menu-horizontal px-1")[
        [
            a(
                href=item.get("href", "#"),
                **item.get("attrs", {}),
            )[
                item.get("label", "")
            ]
            for item in items
        ]
    ]

    return navbar_component(
        left=left,
        center=center,
        right=None,
        tag="nav",
        sticky=True,
        outer_class=class_,
        **final_attrs,
    )


def UIKitFooter(
    text: str = "© pysvsf",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    return _FallbackFooter(
        text=text,
        class_=class_,
        attrs=merge_attrs(attrs, extra_attrs),
        theme=theme,
    )