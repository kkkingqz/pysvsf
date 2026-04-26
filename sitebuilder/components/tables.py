from htpy import div, table, tbody, td, th, thead, tr

from sitebuilder.components.utils import merge_attrs, resolve_theme_class


def Table(
    headers: list[str],
    rows: list[list],
    variant: str = "default",
    class_: str | None = None,
    wrapper_class: str = "overflow-x-auto",
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"table.{variant}",
        fallback="table table-zebra",
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return div(class_=wrapper_class)[
        table(class_=classes, **final_attrs)[
            thead[
                tr[
                    [
                        th[str(header)]
                        for header in headers
                    ]
                ]
            ],
            tbody[
                [
                    tr[
                        [
                            td[str(cell)]
                            for cell in row
                        ]
                    ]
                    for row in rows
                ]
            ],
        ]
    ]