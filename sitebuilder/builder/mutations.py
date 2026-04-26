from copy import deepcopy

from sitebuilder.builder.document import ComponentNode, PageDocument
from sitebuilder.builder.paths import NodePath


class DocumentEditor:
    def __init__(self, document: PageDocument):
        self.document = document

    def get_slot_components(self, slot: str) -> list[ComponentNode]:
        return self.document.slots.setdefault(slot, [])

    def get_node(self, path: NodePath) -> ComponentNode:
        if not path.indexes:
            raise ValueError("Node path must point to a component, not slot root.")

        nodes = self.get_slot_components(path.slot)
        node = nodes[path.indexes[0]]

        for index in path.indexes[1:]:
            node = node.children[index]

        return node

    def get_siblings_and_index(self, path: NodePath):
        if not path.indexes:
            raise ValueError("Cannot get siblings for slot root.")

        if len(path.indexes) == 1:
            siblings = self.get_slot_components(path.slot)
            return siblings, path.indexes[0]

        parent_path = NodePath(
            slot=path.slot,
            indexes=path.indexes[:-1],
        )
        parent = self.get_node(parent_path)

        return parent.children, path.indexes[-1]

    def add_to_slot(self, slot: str, node: ComponentNode):
        self.get_slot_components(slot).append(node)

    def add_child(self, parent_path: NodePath, node: ComponentNode):
        parent = self.get_node(parent_path)
        parent.children.append(node)

    def remove_node(self, path: NodePath):
        siblings, index = self.get_siblings_and_index(path)
        del siblings[index]

    def duplicate_node(self, path: NodePath):
        siblings, index = self.get_siblings_and_index(path)
        siblings.insert(index + 1, deepcopy(siblings[index]))

    def move_up(self, path: NodePath):
        siblings, index = self.get_siblings_and_index(path)

        if index == 0:
            return

        siblings[index - 1], siblings[index] = siblings[index], siblings[index - 1]

    def move_down(self, path: NodePath):
        siblings, index = self.get_siblings_and_index(path)

        if index >= len(siblings) - 1:
            return

        siblings[index + 1], siblings[index] = siblings[index], siblings[index + 1]

    def update_props(self, path: NodePath, props: dict):
        node = self.get_node(path)
        node.props = props

    def update_cache(self, path: NodePath, cache: dict | None):
        node = self.get_node(path)
        node.cache = cache