from django.middleware.csrf import get_token
from htpy import a, button, div, form, h2, input, p

from sitebuilder.builder.paths import format_node_path


def TreePanel(
    *,
    request,
    version,
    document,
    selected_path: str | None,
    wrap: bool = True,
):
    content = [
        h2(class_="card-title")["Structure"],
        p(class_="text-sm opacity-70")[
            "Иерархия slots и компонентов."
        ],
        div(class_="space-y-4")[
            [
                SlotTree(
                    request=request,
                    version=version,
                    slot_name=slot_name,
                    nodes=nodes,
                    selected_path=selected_path,
                )
                for slot_name, nodes in document.slots.items()
            ]
            if document.slots
            else div(class_="alert alert-warning")[
                "Документ пока пуст. Добавь компонент из Palette."
            ]
        ],
    ]

    if not wrap:
        return div(class_="card bg-base-100 shadow-xl")[
            div(class_="card-body")[content]
        ]

    return div(id="editor-tree", class_="card bg-base-100 shadow-xl")[
        div(class_="card-body")[content]
    ]


def SlotTree(*, request, version, slot_name: str, nodes: list, selected_path: str | None):
    return div(class_="border border-base-300 rounded-xl p-3")[
        div(class_="font-bold mb-2")[
            f"slot: {slot_name}"
        ],
        (
            [
                NodeTree(
                    request=request,
                    version=version,
                    node=node,
                    slot_name=slot_name,
                    indexes=[index],
                    selected_path=selected_path,
                )
                for index, node in enumerate(nodes)
            ]
            if nodes
            else div(class_="text-sm opacity-60")["Пустой slot"]
        ),
    ]


def NodeTree(
    *,
    request,
    version,
    node,
    slot_name: str,
    indexes: list[int],
    selected_path: str | None,
):
    path = format_node_path(slot_name, indexes)
    is_selected = path == selected_path

    return div(class_="ml-2 mt-2")[
        div(
            class_=(
                "rounded-lg border p-2 "
                + ("border-primary bg-primary/10" if is_selected else "border-base-300")
            )
        )[
            div(class_="flex items-center justify-between gap-2")[
                a(
                    href=f"/_editor/version/{version.id}/?selected={path}",
                    hx_get=f"/_editor/version/{version.id}/select/?selected={path}",
                    hx_target="#editor-actions-result",
                    hx_swap="innerHTML",
                    class_="font-mono text-sm link link-hover",
                )[
                    node.type
                ],
                NodeActions(
                    request=request,
                    version=version,
                    path=path,
                ),
            ],
            div(class_="text-xs opacity-60 mt-1")[
                path
            ],
        ],
        (
            div(class_="ml-4 border-l border-base-300 pl-3")[
                [
                    NodeTree(
                        request=request,
                        version=version,
                        node=child,
                        slot_name=slot_name,
                        indexes=[*indexes, child_index],
                        selected_path=selected_path,
                    )
                    for child_index, child in enumerate(node.children)
                ]
            ]
            if node.children
            else ""
        ),
    ]


def NodeActions(*, request, version, path: str):
    csrf_token = get_token(request)

    return div(class_="flex gap-1")[
        SmallPostButton(
            csrf_token=csrf_token,
            action=f"/_editor/version/{version.id}/move-up/",
            path=path,
            label="↑",
        ),
        SmallPostButton(
            csrf_token=csrf_token,
            action=f"/_editor/version/{version.id}/move-down/",
            path=path,
            label="↓",
        ),
        SmallPostButton(
            csrf_token=csrf_token,
            action=f"/_editor/version/{version.id}/duplicate/",
            path=path,
            label="⧉",
        ),
        SmallPostButton(
            csrf_token=csrf_token,
            action=f"/_editor/version/{version.id}/remove/",
            path=path,
            label="×",
            class_="btn btn-xs btn-error",
        ),
    ]


def SmallPostButton(
    *,
    csrf_token: str,
    action: str,
    path: str,
    label: str,
    class_: str = "btn btn-xs",
):
    return form(
        method="post",
        action=action,
        hx_post=action,
        hx_target="#editor-actions-result",
        hx_swap="innerHTML",
    )[
        input(type="hidden", name="csrfmiddlewaretoken", value=csrf_token),
        input(type="hidden", name="path", value=path),
        button(type="submit", class_=class_)[label],
    ]