from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.page import PageSpec
from sitebuilder.htmx import hx_attrs, hx_get, hx_post
from sitebuilder.contracts.cache import CachePolicy


components_page = PageSpec(
    slug="components",
    title="Компоненты",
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
                        type="heading",
                        props={
                            "text": "Component library",
                            "level": 1,
                        },
                    ),
                    ComponentSpec(
                        type="text",
                        props={
                            "text": (
                                "Примеры новых компонентов: Form, Input, "
                                "Table и Modal."
                            ),
                            "variant": "muted",
                        },
                    ),
                    ComponentSpec(
                        type="box",
                        props={
                            "attrs": {
                                "id": "global-flash",
                                "aria-live": "polite",
                            },
                        },
                    ),
                    ComponentSpec(
                        type="box",
                        props={
                            "class_": "mt-4",
                            "attrs": hx_get(
                                "/_web/demo-form/status/",
                                target="#form-status",
                                swap="innerHTML",
                                trigger="demo-form-submitted from:body",
                            ),
                        },
                        children=[
                            ComponentSpec(
                                type="box",
                                props={
                                    "attrs": {
                                        "id": "form-status",
                                    },
                                },
                            ),
                        ],
                    ),
                    ComponentSpec(
                        type="card",
                        props={
                            "title": "Form",
                            "variant": "bordered",
                        },
                        children=[
                            ComponentSpec(
                                type="form",
                                props={
                                    "method": "post",
                                    "action": "/_web/demo-form/submit/",
                                    "attrs": hx_attrs(
                                        {"id": "demo-form"},
                                        hx_post(
                                            "/_web/demo-form/submit/",
                                            target="#form-result",
                                            swap="innerHTML",
                                            indicator="#form-loading",
                                            disabled_elt="find button[type='submit']",
                                        ),
                                    ),
                                },
                                children=[
                                    ComponentSpec(
                                        type="csrf",
                                    ),
                                    ComponentSpec(
                                        type="input",
                                        props={
                                            "name": "name",
                                            "label_text": "Имя",
                                            "placeholder": "Введите имя",
                                            "required": True,
                                        },
                                    ),
                                    ComponentSpec(
                                        type="input",
                                        props={
                                            "name": "email",
                                            "label_text": "Email",
                                            "type_": "email",
                                            "placeholder": "user@example.com",
                                        },
                                    ),
                                    ComponentSpec(
                                        type="select",
                                        props={
                                            "name": "topic",
                                            "label_text": "Тема",
                                            "options": [
                                                {
                                                    "label": "Общий вопрос",
                                                    "value": "general",
                                                },
                                                {
                                                    "label": "Технический вопрос",
                                                    "value": "tech",
                                                },
                                                {
                                                    "label": "Другое",
                                                    "value": "other",
                                                },
                                            ],
                                            "value": "tech",
                                        },
                                    ),
                                    ComponentSpec(
                                        type="textarea",
                                        props={
                                            "name": "message",
                                            "label_text": "Сообщение",
                                            "placeholder": "Текст сообщения",
                                        },
                                    ),
                                    ComponentSpec(
                                        type="checkbox",
                                        props={
                                            "name": "agree",
                                            "label_text": "Я согласен с условиями",
                                        },
                                    ),
                                    ComponentSpec(
                                        type="submit",
                                        props={
                                            "label_text": "Отправить",
                                        },
                                    ),

                                    ComponentSpec(
                                        type="box",
                                        props={
                                            "class_": "htmx-indicator text-sm opacity-70",
                                            "attrs": {
                                                "id": "form-loading",
                                            },
                                        },
                                        children=[
                                            ComponentSpec(
                                                type="text",
                                                props={
                                                    "text": "Отправка...",
                                                    "variant": "small",
                                                },
                                            ),
                                        ],
                                    ),

                                ],
                            ),
                            ComponentSpec(
                                type="box",
                                props={
                                    "class_": "mt-6",
                                    "attrs": {
                                        "id": "form-result",
                                        "aria-live": "polite",
                                    },
                                },
                            ),
                        ],
                    ),

                    ComponentSpec(
                        type="card",
                        props={
                            "title": "Table",
                            "variant": "bordered",
                        },
                        children=[
                            ComponentSpec(
                                type="table",
                                props={
                                    "headers": [
                                        "Компонент",
                                        "Назначение",
                                        "Статус",
                                    ],
                                    "rows": [
                                        [
                                            "Form",
                                            "Форма",
                                            "Готово",
                                        ],
                                        [
                                            "Input",
                                            "Поле ввода",
                                            "Готово",
                                        ],
                                        [
                                            "Table",
                                            "Таблица",
                                            "Готово",
                                        ],
                                        [
                                            "Modal",
                                            "Модальное окно",
                                            "Готово",
                                        ],
                                    ],
                                },
                                cache=CachePolicy(
                                    enabled=True,
                                    ttl=120,
                                    vary=["theme"],
                                    tags=["components", "table"],
                                ),
                            ),
                        ],
                    ),

                    ComponentSpec(
                        type="card",
                        props={
                            "title": "Modal",
                            "variant": "bordered",
                        },
                        children=[
                            ComponentSpec(
                                type="modal_open_button",
                                props={
                                    "modal_id": "demo-modal",
                                    "label_text": "Открыть modal",
                                },
                            ),
                            ComponentSpec(
                                type="modal",
                                props={
                                    "id": "demo-modal",
                                    "title": "Demo modal",
                                },
                                children=[
                                    ComponentSpec(
                                        type="text",
                                        props={
                                            "text": (
                                                "Это модальное окно собрано "
                                                "из ComponentSpec и DaisyUI."
                                            ),
                                        },
                                    ),
                                ],
                            ),
                        ],
                    ),
                ],
            ),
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