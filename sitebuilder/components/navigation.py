from htpy import a, div, footer, nav, p

from sitebuilder.components.utils import merge_attrs, resolve_theme_class


def Navbar(
    brand: str = "pysvsf",
    items: list[dict] | None = None,
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    items = items or []

    classes = resolve_theme_class(
        theme=theme,
        key="navbar.default",
        fallback="navbar bg-base-100 shadow-sm",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return nav(class_=classes, **final_attrs)[
        div(class_="flex-1")[
            a(href="/", class_="btn btn-ghost text-xl")[brand]
        ],
        div(class_="flex-none")[
            div(class_="menu menu-horizontal px-1")[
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
        ],
    ]


def Footer(
    text: str = "© pysvsf",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key="footer.default",
        fallback="footer footer-center p-4 bg-base-200 text-base-content",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return footer(class_=classes, **final_attrs)[
        p[text]
    ]