from htpy import body, head, html, link, main, meta, script, title as title_tag


def BaseLayout(title: str, slots, context=None, page=None):
    theme = context.theme if context else None

    body_class = (
        theme.get("layout.body", "min-h-screen bg-base-100 text-base-content")
        if theme
        else "min-h-screen bg-base-100 text-base-content"
    )

    main_class = (
        theme.get("layout.main", "container mx-auto px-4 py-8")
        if theme
        else "container mx-auto px-4 py-8"
    )

    daisyui_theme = theme.daisyui_theme if theme else "light"

    return html(data_theme=daisyui_theme)[
        head[
            meta(charset="utf-8"),
            meta(name="viewport", content="width=device-width, initial-scale=1"),
            title_tag[title],
            link(rel="stylesheet", href="/static/dist/app.css"),
            script(src="/static/vendor/htmx/htmx.min.js")
        ],
        body(class_=body_class)[
            slots.render("header"),
            main(class_=main_class)[
                slots.render("main")
            ],
            slots.render("footer"),
        ],
    ]