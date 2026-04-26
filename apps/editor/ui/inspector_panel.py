import json

from django.middleware.csrf import get_token
from htpy import button, div, form, h2, input, p, textarea


def InspectorPanel(
    *,
    request,
    version,
    selected_path: str | None,
    selected_node,
    wrap: bool = True,
):
    if not selected_path or not selected_node:
        content = [
            h2(class_="card-title")["Inspector"],
            div(class_="alert alert-info")[
                "Выбери компонент в дереве."
            ],
        ]
    else:
        content = [
            h2(class_="card-title")["Inspector"],
            div(class_="text-sm opacity-70")[
                f"Selected: {selected_path}"
            ],
            div(class_="badge badge-primary mt-2")[
                selected_node.type
            ],
            PropsForm(
                request=request,
                version=version,
                selected_path=selected_path,
                selected_node=selected_node,
            ),
        ]

    if not wrap:
        return div(class_="card bg-base-100 shadow-xl")[
            div(class_="card-body")[content]
        ]

    return div(id="editor-inspector", class_="card bg-base-100 shadow-xl")[
        div(class_="card-body")[content]
    ]


def PropsForm(*, request, version, selected_path: str, selected_node):
    csrf_token = get_token(request)

    props_json = json.dumps(
        selected_node.props or {},
        indent=2,
        ensure_ascii=False,
    )

    cache_json = json.dumps(
        selected_node.cache or {},
        indent=2,
        ensure_ascii=False,
    )

    return form(
        method="post",
        action=f"/_editor/version/{version.id}/props/",
        hx_post=f"/_editor/version/{version.id}/props/",
        hx_target="#editor-actions-result",
        hx_swap="innerHTML",
        class_="space-y-4 mt-4",
    )[
        input(type="hidden", name="csrfmiddlewaretoken", value=csrf_token),
        input(type="hidden", name="path", value=selected_path),

        div[
            div(class_="label")[
                div(class_="label-text")["Props JSON"]
            ],
            textarea(
                name="props",
                class_="textarea textarea-bordered font-mono text-sm w-full",
                rows="14",
            )[props_json],
        ],

        div[
            div(class_="label")[
                div(class_="label-text")["Cache JSON"]
            ],
            textarea(
                name="cache",
                class_="textarea textarea-bordered font-mono text-sm w-full",
                rows="8",
            )[cache_json],
        ],

        button(type="submit", class_="btn btn-primary")[
            "Save props"
        ],
    ]