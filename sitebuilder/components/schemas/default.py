from sitebuilder.contracts.props import ComponentSchema, PropSpec


COMMON_ATTRS = {
    "class_": PropSpec(type_=(str, type(None)), required=False),
    "attrs": PropSpec(type_=(dict, type(None)), required=False),
}
COMMON_HTMX_PROPS = {
    "fragment": PropSpec(type_=(str, type(None)), required=False),
    "load_fragment": PropSpec(type_=(str, type(None)), required=False),
    "poll_fragment": PropSpec(type_=(str, type(None)), required=False),
    "poll_every": PropSpec(type_=str, required=False, default="5s"),
    "hx_get_url": PropSpec(type_=(str, type(None)), required=False),
    "hx_post_url": PropSpec(type_=(str, type(None)), required=False),
    "target": PropSpec(type_=(str, type(None)), required=False),
    "swap": PropSpec(type_=str, required=False, default="innerHTML"),
    "trigger": PropSpec(type_=(str, type(None)), required=False),
    "indicator": PropSpec(type_=(str, type(None)), required=False),
    "push_url": PropSpec(type_=(bool, str, type(None)), required=False),
    "include": PropSpec(type_=(str, type(None)), required=False),
    "confirm": PropSpec(type_=(str, type(None)), required=False),
    "disabled_elt": PropSpec(type_=(str, type(None)), required=False),
}

def schema(
    name: str,
    props: dict,
    allow_extra: bool = True,
    htmx: bool = False,
) -> ComponentSchema:
    final_props = {
        **props,
        **COMMON_ATTRS,
    }

    if htmx:
        final_props.update(COMMON_HTMX_PROPS)

    return ComponentSchema(
        name=name,
        props=final_props,
        allow_extra=allow_extra,
    )


default_component_schemas = [
    # HTML / utility
    schema(
        "box",
        {
            "children": PropSpec(type_=(list, type(None)), required=False),
        },
        htmx=True,
    ),
    schema(
        "html",
        {
            "html": PropSpec(type_=str, required=True),
        },
    ),
    schema(
        "oob_box",
        {
            "id": PropSpec(type_=str, required=True),
            "children": PropSpec(type_=(list, type(None)), required=False),
            "swap": PropSpec(type_=str, required=False, default="true"),
        },
    ),

    # Typography
    schema(
        "heading",
        {
            "text": PropSpec(type_=str, required=True),
            "level": PropSpec(type_=int, required=False, default=1),
        },
    ),
    schema(
        "text",
        {
            "text": PropSpec(type_=str, required=True),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
    ),
    schema(
        "stack",
        {
            "children": PropSpec(type_=(list, type(None)), required=False),
            "gap": PropSpec(type_=(str, type(None)), required=False),
        },
    ),

    # Buttons
    schema(
        "button",
        {
            "label": PropSpec(type_=str, required=True),
            "variant": PropSpec(type_=str, required=False, default="primary"),
            "href": PropSpec(type_=(str, type(None)), required=False),
        },
        htmx=True,
    ),

    # Layout
    schema(
        "container",
        {
            "children": PropSpec(type_=(list, type(None)), required=False),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
        htmx=True,
    ),
    schema(
        "section",
        {
            "children": PropSpec(type_=(list, type(None)), required=False),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
        htmx=True,
    ),
    schema(
        "grid",
        {
            "children": PropSpec(type_=(list, type(None)), required=False),
            "columns": PropSpec(type_=int, required=False, default=3),
            "gap": PropSpec(type_=str, required=False, default="gap-6"),
        },
        htmx=True,
    ),

    # Blocks
    schema(
        "card",
        {
            "title": PropSpec(type_=(str, type(None)), required=False),
            "text": PropSpec(type_=(str, type(None)), required=False),
            "children": PropSpec(type_=(list, type(None)), required=False),
            "variant": PropSpec(type_=str, required=False, default="default"),
            "body_attrs": PropSpec(type_=(dict, type(None)), required=False),
        },
        htmx=True,
    ),
    schema(
        "alert",
        {
            "text": PropSpec(type_=str, required=True),
            "variant": PropSpec(type_=str, required=False, default="info"),
        },
    ),
    schema(
        "badge",
        {
            "text": PropSpec(type_=str, required=True),
            "variant": PropSpec(type_=str, required=False, default="neutral"),
        },
    ),

    # Navigation
    schema(
        "navbar",
        {
            "brand": PropSpec(type_=str, required=False, default="pysvsf"),
            "items": PropSpec(type_=(list, type(None)), required=False),
        },
    ),
    schema(
        "footer",
        {
            "text": PropSpec(type_=str, required=False, default="© pysvsf"),
        },
    ),

    # Forms
    schema(
        "form",
        {
            "children": PropSpec(type_=(list, type(None)), required=False),
            "method": PropSpec(type_=str, required=False, default="post"),
            "action": PropSpec(type_=str, required=False, default=""),
        },
        htmx=True,
    ),
    schema(
        "csrf",
        {},
    ),
    schema(
        "input",
        {
            "name": PropSpec(type_=str, required=True),
            "label_text": PropSpec(type_=(str, type(None)), required=False),
            "type_": PropSpec(type_=str, required=False, default="text"),
            "value": PropSpec(type_=(str, type(None)), required=False),
            "placeholder": PropSpec(type_=(str, type(None)), required=False),
            "required": PropSpec(type_=bool, required=False, default=False),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
    ),
    schema(
        "textarea",
        {
            "name": PropSpec(type_=str, required=True),
            "label_text": PropSpec(type_=(str, type(None)), required=False),
            "value": PropSpec(type_=str, required=False, default=""),
            "placeholder": PropSpec(type_=(str, type(None)), required=False),
            "required": PropSpec(type_=bool, required=False, default=False),
            "rows": PropSpec(type_=int, required=False, default=4),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
    ),
    schema(
        "select",
        {
            "name": PropSpec(type_=str, required=True),
            "options": PropSpec(type_=list, required=True),
            "label_text": PropSpec(type_=(str, type(None)), required=False),
            "value": PropSpec(type_=(str, type(None)), required=False),
            "required": PropSpec(type_=bool, required=False, default=False),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
    ),
    schema(
        "checkbox",
        {
            "name": PropSpec(type_=str, required=True),
            "label_text": PropSpec(type_=str, required=True),
            "checked": PropSpec(type_=bool, required=False, default=False),
            "value": PropSpec(type_=str, required=False, default="1"),
            "variant": PropSpec(type_=str, required=False, default="default"),
        },
    ),
    schema(
        "submit",
        {
            "label_text": PropSpec(type_=str, required=False, default="Отправить"),
            "variant": PropSpec(type_=str, required=False, default="primary"),
        },
    ),

    # Table
    schema(
        "table",
        {
            "headers": PropSpec(type_=list, required=True),
            "rows": PropSpec(type_=list, required=True),
            "variant": PropSpec(type_=str, required=False, default="default"),
            "wrapper_class": PropSpec(type_=str, required=False, default="overflow-x-auto"),
        },
    ),

    # Modal
    schema(
        "modal",
        {
            "id": PropSpec(type_=str, required=True),
            "title": PropSpec(type_=(str, type(None)), required=False),
            "children": PropSpec(type_=(list, type(None)), required=False),
            "close_text": PropSpec(type_=str, required=False, default="Закрыть"),
            "variant": PropSpec(type_=str, required=False, default="default"),
            "box_class": PropSpec(type_=(str, type(None)), required=False),
        },
    ),
    schema(
        "modal_open_button",
        {
            "modal_id": PropSpec(type_=str, required=True),
            "label_text": PropSpec(type_=str, required=False, default="Открыть"),
            "variant": PropSpec(type_=str, required=False, default="primary"),
        },
    ),
]