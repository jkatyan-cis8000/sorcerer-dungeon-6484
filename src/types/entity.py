from dataclasses import dataclass
from typing import Tuple

from src.types.map import GridCoordinate


@dataclass
class Entity:
    position: GridCoordinate


@dataclass
class Player(Entity):
    hp: int
    max_hp: int


@dataclass
class Monster(Entity):
    hp: int
    attack: int


@dataclass
class TreasureChest(Entity):
    hp_restore: Tuple[int, int]
