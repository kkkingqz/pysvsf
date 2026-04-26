from htpy import input as input_tag


def input_component(
    *,
    name: str | None = None,
    value: str | None = None,
    placeholder: str | None = None,
    type: str = "text",
    disabled: bool = False,
    required: bool = False,
    class_: str | None = None,
    **attrs,
):
    classes = ["input input-bordered w-full"]

    if class_:
        classes.append(class_)

    attrs["class_"] = " ".join(classes)
    attrs["type"] = type

    if name:
        attrs["name"] = name

    if value is not None:
        attrs["value"] = value

    if placeholder:
        attrs["placeholder"] = placeholder

    if disabled:
        attrs["disabled"] = "true"

    if required:
        attrs["required"] = "true"

    return input_tag(**attrs)