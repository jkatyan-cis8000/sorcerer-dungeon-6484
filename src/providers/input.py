from src.types.map import TileType


def get_direction_from_key(key: str) -> tuple[int, int] | None:
    """Convert WASD key to direction tuple (dx, dy)."""
    if key == 'w':
        return (0, -1)
    elif key == 's':
        return (0, 1)
    elif key == 'a':
        return (-1, 0)
    elif key == 'd':
        return (1, 0)
    return None


def get_tile_char(tile: TileType) -> str:
    """Convert TileType to display character."""
    chars = {
        TileType.WALL: '#',
        TileType.FLOOR: '.',
        TileType.DOOR: 'D',
        TileType.START: 'S',
        TileType.CHEST: '$'
    }
    return chars.get(tile, '?')
