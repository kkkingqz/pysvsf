from dataclasses import dataclass


@dataclass
class NodePath:
    slot: str
    indexes: list[int]


def parse_node_path(value: str) -> NodePath:
    if ":" not in value:
        raise ValueError("Invalid node path format. Expected 'slot:0.1'.")

    slot, raw_indexes = value.split(":", 1)

    if raw_indexes == "":
        return NodePath(slot=slot, indexes=[])

    indexes = [int(part) for part in raw_indexes.split(".")]

    return NodePath(slot=slot, indexes=indexes)


def format_node_path(slot: str, indexes: list[int]) -> str:
    if not indexes:
        return f"{slot}:"

    return f"{slot}:{'.'.join(str(i) for i in indexes)}"