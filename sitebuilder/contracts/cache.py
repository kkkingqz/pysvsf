from dataclasses import dataclass, field


@dataclass
class CachePolicy:
    enabled: bool = False
    ttl: int = 300
    key: str | None = None
    tags: list[str] = field(default_factory=list)
    vary: list[str] = field(default_factory=list)