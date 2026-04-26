from sitebuilder.builder.document import ComponentNode, PageDocument
from sitebuilder.builder.paths import parse_node_path


def get_selected_node(
    document: PageDocument,
    selected_path: str | None,
) -> ComponentNode | None:
    if not selected_path:
        return None

    parsed = parse_node_path(selected_path)

    if not parsed.indexes:
        return None

    nodes = document.slots.get(parsed.slot, [])

    if not nodes:
        return None

    try:
        node = nodes[parsed.indexes[0]]

        for index in parsed.indexes[1:]:
            node = node.children[index]

        return node

    except IndexError:
        return None