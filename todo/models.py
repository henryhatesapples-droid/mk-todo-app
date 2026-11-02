from dataclasses import dataclass, field
from datetime import date


@dataclass
class Task:
    title: str
    due: date | None = None
    done: bool = False
    tags: list[str] = field(default_factory=list)
