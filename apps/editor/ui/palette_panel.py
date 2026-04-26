from django.middleware.csrf import get_token
from htpy import button, div, form, h2, input, p

from sitebuilder.builder.palette import get_component_templates_by_category


def PalettePanel(*, request, version, selected_path: str | None):
    grouped = get_component_templates_by_category()

    return div(class_="card bg-base-100 shadow-xl")[
        div(class_="card-body")[
            h2(class_="card-title")["Palette"],
            p(class_="text-sm opacity-70")[
                "Добавляй компоненты в slot main или внутрь выбранного узла."
            ],
            [
                div(class_="space-y-2 mt-4")[
                    div(class_="font-semibold text-sm uppercase opacity-70")[
                        category
                    ],
                    [
                        ComponentAddForm(
                            request=request,
                            version=version,
                            template=template,
                            selected_path=selected_path,
                        )
                        for template in templates
                    ],
                ]
                for category, templates in grouped.items()
            ],
        ],
    ]


def ComponentAddForm(*, request, version, template, selected_path: str | None):
    csrf_token = get_token(request)
    action = f"/_editor/version/{version.id}/add/"

    return div(class_="border border-base-300 rounded-lg p-2")[
        div(class_="flex items-center justify-between gap-2")[
            div[
                div(class_="font-medium")[template.label],
                div(class_="text-xs opacity-60")[template.type],
            ],
            div(class_="flex gap-1")[
                form(
                    method="post",
                    action=action,
                    hx_post=action,
                    hx_target="#editor-actions-result",
                    hx_swap="innerHTML",
                )[
                    input(type="hidden", name="csrfmiddlewaretoken", value=csrf_token),
                    input(type="hidden", name="component_type", value=template.type),
                    input(type="hidden", name="slot", value="main"),
                    button(type="submit", class_="btn btn-xs btn-primary")[
                        "+ main"
                    ],
                ],
                (
                    form(
                        method="post",
                        action=action,
                        hx_post=action,
                        hx_target="#editor-actions-result",
                        hx_swap="innerHTML",
                    )[
                        input(type="hidden", name="csrfmiddlewaretoken", value=csrf_token),
                        input(type="hidden", name="component_type", value=template.type),
                        input(type="hidden", name="slot", value="main"),
                        input(type="hidden", name="parent_path", value=selected_path),
                        button(type="submit", class_="btn btn-xs btn-secondary")[
                            "+ child"
                        ],
                    ]
                    if selected_path
                    else ""
                ),
            ],
        ],
    ]