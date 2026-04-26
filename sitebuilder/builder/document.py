from dataclasses import dataclass, field


@dataclass
class ComponentNode:
    type: str
    props: dict = field(default_factory=dict)
    children: list["ComponentNode"] = field(default_factory=list)
    cache: dict | None = None


@dataclass
class PageDocument:
    slots: dict[str, list[ComponentNode]] = field(default_factory=dict)