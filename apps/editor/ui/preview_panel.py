from htpy import a, div, h2, iframe


def PreviewPanel(*, version, wrap: bool = True):
    page = version.page

    base_url = f"/{page.slug}/?preview=version&version={version.version}"
    # cache-buster, чтобы iframe гарантированно обновлялся после POST
    url = f"{base_url}&_editor_ts={version.updated_at.timestamp()}"

    content = [
        div(class_="flex items-center justify-between gap-2")[
            h2(class_="card-title")[
                "Live preview"
            ],
            div(class_="flex gap-2")[
                a(
                    href=base_url,
                    target="_blank",
                    class_="btn btn-xs btn-outline",
                )[
                    "Open"
                ],
                a(
                    href=f"/_editor/version/{version.id}/",
                    class_="btn btn-xs btn-primary",
                )[
                    "Refresh"
                ],
            ],
        ],
        div(class_="text-xs opacity-70 mb-2 break-all")[
            base_url
        ],
        div(class_="border border-base-300 rounded-xl overflow-hidden bg-white")[
            iframe(
                src=url,
                class_="w-full bg-white",
                style="height: calc(100vh - 220px); min-height: 520px; border: 0;",
            ),
        ],
    ]

    if not wrap:
        return div(class_="card bg-base-100 shadow-xl")[
            div(class_="card-body")[content]
        ]

    return div(id="editor-preview", class_="card bg-base-100 shadow-xl")[
        div(class_="card-body")[content]
    ]