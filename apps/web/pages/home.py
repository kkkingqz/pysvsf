from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.page import PageSpec
from sitebuilder.htmx import hx_attrs, hx_get_fragment


home_page = PageSpec(
    slug="home",
    title="pysvsf",
    layout="base",
    slots={
        "header": [
            ComponentSpec(
                type="navbar",
                props={
                    "brand": "pysvsf",
                    "items": [
                        {"label": "Главная", "href": "/"},
                        {"label": "О проекте", "href": "/about/"},
                        {"label": "Компоненты", "href": "/components/"},
                    ],
                },
            ),
        ],
        "main": [
            ComponentSpec(
                type="stack",
                children=[
                    ComponentSpec(
                        type="badge",
                        props={
                            "text": "Python-first site builder",
                            "variant": "primary",
                        },
                    ),
                    ComponentSpec(
                        type="heading",
                        props={
                            "text": "pysvsf",
                            "level": 1,
                        },
                    ),
                    ComponentSpec(
                        type="text",
                        props={
                            "text": (
                                "Конструктор простых сайтов на Django, htpy, "
                                "HTMX, Tailwind и DaisyUI."
                            ),
                        },
                    ),
                    ComponentSpec(
                        type="alert",
                        props={
                            "text": "Страница собрана из Python-схемы PageSpec.",
                            "variant": "success",
                        },
                    ),
                    ComponentSpec(
                        type="grid",
                        props={
                            "columns": 3,
                        },
                        children=[
                            ComponentSpec(
                                type="card",
                                props={
                                    "title": "Django backend",
                                    "text": (
                                        "Маршрутизация, настройки, ORM "
                                        "и интеграция с проектом."
                                    ),
                                },
                            ),
                            ComponentSpec(
                                type="card",
                                props={
                                    "title": "htpy UI",
                                    "text": (
                                        "Все страницы и компоненты создаются "
                                        "из Python."
                                    ),
                                },
                            ),
                            ComponentSpec(
                                type="card",
                                props={
                                    "title": "HTMX ready",
                                    "text": (
                                        "Фрагменты можно загружать без полной "
                                        "перезагрузки страницы."
                                    ),
                                },
                            ),
                        ],
                    ),
                    ComponentSpec(
                        type="button",
                        props={
                            "label": "Загрузить HTMX-фрагмент",
                            "variant": "primary",
                            "attrs": hx_get_fragment(
                                "demo-card",
                                target="#demo-fragment",
                                swap="innerHTML",
                            ),
                        },
                    ),
                    ComponentSpec(
                        type="box",
                        props={
                            "class_": "mt-6",
                            "attrs": hx_attrs(
                                {
                                    "id": "demo-fragment",
                                },
                                {
                                    "aria-live": "polite",
                                },
                            ),
                        },
                    ),
                    ComponentSpec(
                        type="button",
                        props={
                            "label": "О проекте",
                            "variant": "secondary",
                            "href": "/about/",
                        },
                    ),
                ],
            )
        ],
        "footer": [
            ComponentSpec(
                type="footer",
                props={
                    "text": "© pysvsf — Python-first site builder",
                },
            ),
        ],
    },
)