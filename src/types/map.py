from dataclasses import dataclass
from enum import Enum


class TileType(Enum):
    WALL = "#"
    FLOOR = "."
    DOOR = "D"
    START = "S"
    CHEST = "$"


@dataclass
class GridCoordinate:
    x: int
    y: int


@dataclass
class GameMap:
    grid: list[list[TileType]]
    width: int = 80
    height: int = 80
