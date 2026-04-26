from dataclasses import dataclass
from typing import Any

from sitebuilder.contracts.context import RenderContext


@dataclass
class BaseRenderer:
    context: RenderContext

    def render(self, *args, **kwargs) -> Any:
        raise NotImplementedError(
            f"{self.__class__.__name__} must implement render()"
        )