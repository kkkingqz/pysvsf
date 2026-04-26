from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.fragment import FragmentSpec


def make_form_result_fragment(
    name: str,
    email: str,
    topic: str,
    message: str,
) -> FragmentSpec:
    return FragmentSpec(
        name="form-result",
        components=[
            ComponentSpec(
                type="oob_box",
                props={
                    "id": "global-flash",
                    "class_": "mb-6",
                },
                children=[
                    ComponentSpec(
                        type="alert",
                        props={
                            "text": "OOB update: форма успешно обработана.",
                            "variant": "success",
                        },
                    ),
                ],
            ),
            ComponentSpec(
                type="alert",
                props={
                    "text": (
                        f"Форма получена. Имя: {name or 'не указано'}, "
                        f"email: {email or 'не указан'}."
                    ),
                    "variant": "success",
                },
            ),
            ComponentSpec(
                type="card",
                props={
                    "title": "Данные формы",
                    "variant": "bordered",
                },
                children=[
                    ComponentSpec(
                        type="table",
                        props={
                            "headers": ["Поле", "Значение"],
                            "rows": [
                                ["Имя", name or "—"],
                                ["Email", email or "—"],
                                ["Тема", topic or "—"],
                                ["Сообщение", message or "—"],
                            ],
                        },
                    ),
                ],
            ),
        ],
    )