from htpy import a, body, div, head, html, link, main, meta, script, title as title_tag

from apps.editor.ui.inspector_panel import InspectorPanel
from apps.editor.ui.palette_panel import PalettePanel
from apps.editor.ui.preview_panel import PreviewPanel
from apps.editor.ui.tree_panel import TreePanel


def EditorPage(
    *,
    request,
    version,
    document,
    selected_path: str | None,
    selected_node,
):
    page = version.page

    return html(data_theme="dark")[
        head[
            meta(charset="utf-8"),
            meta(name="viewport", content="width=device-width, initial-scale=1"),
            title_tag[f"Editor: {page.slug} v{version.version}"],
            link(rel="stylesheet", href="/static/dist/app.css"),
            script(src="/static/vendor/htmx/htmx.min.js"),
        ],
        body(class_="min-h-screen bg-base-200 text-base-content")[
            div(class_="navbar bg-base-100 border-b border-base-300 sticky top-0 z-50")[
                div(class_="flex-1")[
                    a(
                        href="/admin/content/sitepage/",
                        class_="btn btn-ghost text-xl",
                    )[
                        "pysvsf editor"
                    ],
                    div(class_="ml-4 text-sm opacity-70")[
                        f"{page.slug} / v{version.version} / {version.status}"
                    ],
                ],
                div(class_="flex-none gap-2")[
                    a(
                        href=f"/{page.slug}/?preview=version&version={version.version}",
                        target="_blank",
                        class_="btn btn-sm btn-outline",
                    )[
                        "Open preview"
                    ],
                    a(
                        href=f"/admin/content/sitepage/{page.id}/change/",
                        class_="btn btn-sm btn-secondary",
                    )[
                        "Back to admin"
                    ],
                ],
            ],

            # Hidden-ish result target for HTMX responses.
            div(id="editor-actions-result", class_="hidden"),

            main(class_="p-4")[
                div(class_="grid grid-cols-1 xl:grid-cols-12 gap-4 items-start")[
                    div(class_="xl:col-span-3 space-y-4")[
                        PalettePanel(
                            request=request,
                            version=version,
                            selected_path=selected_path,
                        ),
                    ],
                    div(class_="xl:col-span-4 space-y-4")[
                        TreePanel(
                            request=request,
                            version=version,
                            document=document,
                            selected_path=selected_path,
                        ),
                        InspectorPanel(
                            request=request,
                            version=version,
                            selected_path=selected_path,
                            selected_node=selected_node,
                        ),
                    ],
                    div(class_="xl:col-span-5")[
                        div(class_="xl:sticky xl:top-20")[
                            PreviewPanel(version=version),
                        ],
                    ],
                ],
            ],
        ],
    ]