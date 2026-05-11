from src.types.map import GameMap, TileType
from src.types.entity import Player, Entity
from src.types.game import GameState
from src.config.settings import GRID_WIDTH, GRID_HEIGHT


def can_move_to(grid: list[list[TileType]], pos: tuple[int, int]) -> bool:
    """Check if player can move to the given position."""
    x, y = pos
    if x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT:
        return False
    tile = grid[y][x]
    return tile in (TileType.FLOOR, TileType.DOOR, TileType.CHEST)


def move_player(player: Player, direction: tuple[int, int], game_map: GameMap) -> tuple[int, int] | None:
    """Calculate new player position after movement, or None if blocked."""
    new_x = player.position.x + direction[0]
    new_y = player.position.y + direction[1]
    new_pos = (new_x, new_y)
    
    if can_move_to(game_map.grid, new_pos):
        return new_pos
    return None
