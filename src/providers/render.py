from src.types.map import GameMap
from src.types.entity import Entity, Player, Monster, TreasureChest


def render_map(screen: list[list[str]], game_map: GameMap, entities: list[Entity]) -> None:
    """Draw the grid onto the screen buffer.
    
    Characters: # for walls, . for floor, @ for player, D for door, $ for chest, M for monster
    """
    width = game_map.width
    height = game_map.height
    
    for y in range(height):
        for x in range(width):
            screen[y][x] = '.'
    
    for y in range(height):
        for x in range(width):
            tile = game_map.grid[y][x]
            screen[y][x] = _tile_to_char(tile)
    
    for entity in entities:
        if isinstance(entity, Player):
            screen[entity.position.y][entity.position.x] = '@'
        elif isinstance(entity, Monster):
            screen[entity.position.y][entity.position.x] = 'M'
        elif isinstance(entity, TreasureChest):
            screen[entity.position.y][entity.position.x] = '$'


def _tile_to_char(tile: int) -> str:
    """Convert tile type to display character."""
    if tile == 1:  # WALL
        return '#'
    elif tile == 0:  # FLOOR
        return '.'
    elif tile == 2:  # DOOR
        return 'D'
    elif tile == 3:  # START
        return 'S'
    elif tile == 4:  # CHEST
        return '$'
    return '?'
