from sitebuilder.builder.document import ComponentNode, PageDocument


def document_from_schema(schema: dict) -> PageDocument:
    slots = schema.get("slots", {})

    return PageDocument(
        slots={
            slot_name: [
                component_from_dict(raw_component)
                for raw_component in raw_components
            ]
            for slot_name, raw_components in slots.items()
        }
    )


def document_to_schema(document: PageDocument) -> dict:
    return {
        "slots": {
            slot_name: [
                component_to_dict(component)
                for component in components
            ]
            for slot_name, components in document.slots.items()
        }
    }


def component_from_dict(data: dict) -> ComponentNode:
    return ComponentNode(
        type=data["type"],
        props=data.get("props", {}),
        children=[
            component_from_dict(child)
            for child in data.get("children", [])
        ],
        cache=data.get("cache"),
    )


def component_to_dict(node: ComponentNode) -> dict:
    data = {
        "type": node.type,
        "props": node.props or {},
    }

    if node.children:
        data["children"] = [
            component_to_dict(child)
            for child in node.children
        ]

    if node.cache:
        data["cache"] = node.cache

    return data