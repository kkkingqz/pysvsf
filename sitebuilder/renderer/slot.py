from dataclasses import dataclass

from sitebuilder.contracts.page import PageSpec
from sitebuilder.renderer.base import BaseRenderer
from sitebuilder.renderer.component import ComponentRenderer


class RenderedSlots:
    def __init__(self, slots: dict):
        self._slots = slots

    def render(self, name: str):
        return self._slots.get(name, [])

    def get(self, name: str):
        return self.render(name)

    def has(self, name: str) -> bool:
        return bool(self._slots.get(name))

    def names(self) -> list[str]:
        return list(self._slots.keys())

    def all(self) -> dict:
        return dict(self._slots)


@dataclass
class SlotRenderer(BaseRenderer):
    component_renderer: ComponentRenderer

    def render(self, page: PageSpec) -> RenderedSlots:
        rendered = {}

        for slot_name, components in page.slots.items():
            rendered[slot_name] = [
                self.component_renderer.render(component)
                for component in components
            ]

        return RenderedSlots(rendered)