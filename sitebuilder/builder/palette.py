from dataclasses import dataclass, field


@dataclass
class ComponentTemplate:
    type: str
    label: str
    category: str
    default_props: dict = field(default_factory=dict)
    accepts_children: bool = False


DEFAULT_COMPONENT_TEMPLATES = [
    ComponentTemplate(
        "heading",
        "Heading",
        "Typography",
        {"text": "Новый заголовок", "level": 2},
    ),
    ComponentTemplate(
        "text",
        "Text",
        "Typography",
        {"text": "Новый текст"},
    ),
    ComponentTemplate(
        "button",
        "Button",
        "Actions",
        {"label": "Кнопка", "variant": "primary"},
    ),
    ComponentTemplate(
        "alert",
        "Alert",
        "Feedback",
        {"text": "Сообщение", "variant": "info"},
    ),
    ComponentTemplate(
        "badge",
        "Badge",
        "Feedback",
        {"text": "Badge", "variant": "primary"},
    ),

    ComponentTemplate("box", "Box", "Layout", {}, True),
    ComponentTemplate("stack", "Stack", "Layout", {}, True),
    ComponentTemplate("section", "Section", "Layout", {}, True),
    ComponentTemplate("container", "Container", "Layout", {}, True),
    ComponentTemplate("grid", "Grid", "Layout", {"columns": 2}, True),
    ComponentTemplate(
        "card",
        "Card",
        "Layout",
        {"title": "Card title", "text": "Card text"},
        True,
    ),

    ComponentTemplate("form", "Form", "Forms", {"method": "post", "action": ""}, True),
    ComponentTemplate(
        "input",
        "Input",
        "Forms",
        {"name": "field", "label_text": "Field"},
    ),
    ComponentTemplate(
        "textarea",
        "Textarea",
        "Forms",
        {"name": "message", "label_text": "Message"},
    ),
    ComponentTemplate(
        "select",
        "Select",
        "Forms",
        {
            "name": "option",
            "label_text": "Option",
            "options": [
                {"label": "Option 1", "value": "1"},
                {"label": "Option 2", "value": "2"},
            ],
        },
    ),
    ComponentTemplate(
        "checkbox",
        "Checkbox",
        "Forms",
        {"name": "agree", "label_text": "Agree"},
    ),
    ComponentTemplate(
        "submit",
        "Submit",
        "Forms",
        {"label_text": "Submit"},
    ),

    ComponentTemplate(
        "table",
        "Table",
        "Data",
        {
            "headers": ["A", "B"],
            "rows": [["1", "2"]],
        },
    ),

    ComponentTemplate(
        "modal",
        "Modal",
        "Overlays",
        {"id": "modal-1", "title": "Modal"},
        True,
    ),
    ComponentTemplate(
        "modal_open_button",
        "Modal open button",
        "Overlays",
        {"modal_id": "modal-1", "label_text": "Open modal"},
    ),

    ComponentTemplate(
        "navbar",
        "Navbar",
        "Navigation",
        {
            "brand": "Brand",
            "items": [
                {"label": "Home", "href": "/"},
            ],
        },
    ),
    ComponentTemplate(
        "footer",
        "Footer",
        "Navigation",
        {"text": "Footer"},
    ),
]


def get_component_templates() -> list[ComponentTemplate]:
    return DEFAULT_COMPONENT_TEMPLATES


def get_component_template(component_type: str) -> ComponentTemplate:
    for template in DEFAULT_COMPONENT_TEMPLATES:
        if template.type == component_type:
            return template

    raise KeyError(f"Unknown component template: {component_type}")


def get_component_templates_by_category() -> dict[str, list[ComponentTemplate]]:
    grouped: dict[str, list[ComponentTemplate]] = {}

    for template in DEFAULT_COMPONENT_TEMPLATES:
        grouped.setdefault(template.category, []).append(template)

    return grouped