from dataclasses import dataclass, field
from .enemy import Enemy

@dataclass
class Boss(Enemy):
    voice_lines: list = field(default_factory=list)