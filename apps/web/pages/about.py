from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.page import PageSpec
from sitebuilder.contracts.cache import CachePolicy


about_page = PageSpec(
    slug="about",
    title="О проекте",
    layout="base",
    cache=CachePolicy(
        enabled=True,
        ttl=120,
        vary=["theme", "path"],
        tags=["page", "about"],
    ),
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
                        type="heading",
                        props={
                            "text": "О проекте",
                            "level": 1,
                        },
                    ),
                    ComponentSpec(
                        type="text",
                        props={
                            "text": (
                                "pysvsf — это экспериментальный framework для создания "
                                "простых сайтов из Python-компонентов."
                            ),
                        },
                    ),
                    ComponentSpec(
                        type="card",
                        props={
                            "title": "Архитектурная идея",
                            "text": (
                                "Движок sitebuilder отвечает за рендеринг, темы, "
                                "плагины и компоненты. Конкретный сайт отвечает "
                                "за страницы, данные и бизнес-логику."
                            ),
                            "variant": "bordered",
                        },
                    ),
                    ComponentSpec(
                        type="button",
                        props={
                            "label": "На главную",
                            "variant": "secondary",
                            "href": "/",
                        },
                    ),
                ],
            )
        ],
        "footer": [
            ComponentSpec(
                type="footer",
                props={
                    "text": "© pysvsf",
                },
            ),
        ],
    },
)