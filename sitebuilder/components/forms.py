from htpy import button, div, form, input, label, option, select, span, textarea

from sitebuilder.components.utils import (
    build_htmx_attrs,
    merge_attrs,
    merge_component_attrs,
    resolve_theme_class,
)

from django.middleware.csrf import get_token

def CsrfToken(
    context=None,
):
    if not context or not context.request:
        return ""

    return input(
        type="hidden",
        name="csrfmiddlewaretoken",
        value=get_token(context.request),
    )

def Form(
    children=None,
    method: str = "post",
    action: str = "",
    class_: str | None = None,
    attrs: dict | None = None,

    # HTMX patterns
    hx_post_url: str | None = None,
    hx_get_url: str | None = None,
    target: str | None = None,
    swap: str = "innerHTML",
    trigger: str | None = None,
    indicator: str | None = None,
    include: str | None = None,
    confirm: str | None = None,
    disabled_elt: str | None = None,

    theme=None,
    **extra_attrs,
):
    children = children or []

    classes = resolve_theme_class(
        theme=theme,
        key="form.default",
        fallback="space-y-4",
        class_=class_,
    )

    htmx_attrs = build_htmx_attrs(
        hx_get_url=hx_get_url,
        hx_post_url=hx_post_url,
        target=target,
        swap=swap,
        trigger=trigger,
        indicator=indicator,
        include=include,
        confirm=confirm,
        disabled_elt=disabled_elt,
    )

    final_attrs = merge_component_attrs(
        attrs=attrs,
        htmx_attrs=htmx_attrs,
        extra_attrs=extra_attrs,
    )

    return form(
        method=method,
        action=action,
        class_=classes,
        **final_attrs,
    )[children]


def Input(
    name: str,
    label_text: str | None = None,
    type_: str = "text",
    value: str | None = None,
    placeholder: str | None = None,
    required: bool = False,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"input.{variant}",
        fallback="input input-bordered w-full",
        class_=class_,
    )

    input_attrs = {
        "type": type_,
        "name": name,
        "class_": classes,
        "required": required,
    }

    if value is not None:
        input_attrs["value"] = value

    if placeholder is not None:
        input_attrs["placeholder"] = placeholder

    final_attrs = merge_attrs(attrs, extra_attrs)
    input_attrs.update(final_attrs)

    control = input(**input_attrs)

    if not label_text:
        return control

    return div(class_="form-control w-full")[
        label(class_="label")[
            span(class_="label-text")[label_text]
        ],
        control,
    ]


def Textarea(
    name: str,
    label_text: str | None = None,
    value: str = "",
    placeholder: str | None = None,
    required: bool = False,
    rows: int = 4,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"textarea.{variant}",
        fallback="textarea textarea-bordered w-full",
        class_=class_,
    )

    textarea_attrs = {
        "name": name,
        "class_": classes,
        "required": required,
        "rows": rows,
    }

    if placeholder is not None:
        textarea_attrs["placeholder"] = placeholder

    final_attrs = merge_attrs(attrs, extra_attrs)
    textarea_attrs.update(final_attrs)

    control = textarea(**textarea_attrs)[value]

    if not label_text:
        return control

    return div(class_="form-control w-full")[
        label(class_="label")[
            span(class_="label-text")[label_text]
        ],
        control,
    ]


def Select(
    name: str,
    options: list[dict],
    label_text: str | None = None,
    value: str | None = None,
    required: bool = False,
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"select.{variant}",
        fallback="select select-bordered w-full",
        class_=class_,
    )

    select_attrs = {
        "name": name,
        "class_": classes,
        "required": required,
    }

    final_attrs = merge_attrs(attrs, extra_attrs)
    select_attrs.update(final_attrs)

    rendered_options = []

    for item in options:
        option_value = str(item.get("value", ""))
        option_label = item.get("label", option_value)

        option_attrs = {
            "value": option_value,
        }

        if value is not None and option_value == str(value):
            option_attrs["selected"] = True

        rendered_options.append(
            option(**option_attrs)[option_label]
        )

    control = select(**select_attrs)[rendered_options]

    if not label_text:
        return control

    return div(class_="form-control w-full")[
        label(class_="label")[
            span(class_="label-text")[label_text]
        ],
        control,
    ]


def Checkbox(
    name: str,
    label_text: str,
    checked: bool = False,
    value: str = "1",
    variant: str = "default",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    classes = resolve_theme_class(
        theme=theme,
        key=f"checkbox.{variant}",
        fallback="checkbox checkbox-primary",
        class_=class_,
    )

    checkbox_attrs = {
        "type": "checkbox",
        "name": name,
        "value": value,
        "checked": checked,
        "class_": classes,
    }

    final_attrs = merge_attrs(attrs, extra_attrs)
    checkbox_attrs.update(final_attrs)

    return div(class_="form-control")[
        label(class_="label cursor-pointer justify-start gap-3")[
            input(**checkbox_attrs),
            span(class_="label-text")[label_text],
        ]
    ]


def SubmitButton(
    label_text: str = "Отправить",
    variant: str = "primary",
    class_: str | None = None,
    attrs: dict | None = None,
    theme=None,
    **extra_attrs,
):
    fallback = {
        "primary": "btn btn-primary",
        "secondary": "btn btn-secondary",
        "success": "btn btn-success",
        "warning": "btn btn-warning",
        "error": "btn btn-error",
    }.get(variant, "btn btn-primary")

    classes = resolve_theme_class(
        theme=theme,
        key=f"button.{variant}",
        fallback=fallback,
        class_=class_,
    )

    final_attrs = merge_attrs(attrs, extra_attrs)

    return button(type="submit", class_=classes, **final_attrs)[label_text]