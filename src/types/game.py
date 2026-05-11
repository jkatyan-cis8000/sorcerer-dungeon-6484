from dataclasses import dataclass
from typing import List

from src.types.entity import Monster, Player, TreasureChest
from src.types.map import GameMap


@dataclass
class GameState:
    current_level: int
    player: Player
    map: GameMap
    monsters: List[Monster]
    treasures: List[TreasureChest]


@dataclass
class LevelInfo:
    level: int
    monster_count: int
