from src.types.entity import Player, Monster, TreasureChest
from src.types.map import GameMap, GridCoordinate
from src.config.settings import MAX_PLAYER_HP, HP_RESTORE_RANGE


def create_player() -> Player:
    return Player(
        position=GridCoordinate(x=1, y=1),
        hp=MAX_PLAYER_HP,
        max_hp=MAX_PLAYER_HP
    )


def create_monster(position: GridCoordinate, difficulty: str = 'medium') -> Monster:
    from src.config.difficulty import MONSTER_STATS
    
    stats = MONSTER_STATS[difficulty]
    
    return Monster(
        position=position,
        hp=stats['hp'],
        attack=stats['attack']
    )


def create_chest(position: GridCoordinate) -> TreasureChest:
    restore_min, restore_max = HP_RESTORE_RANGE
    hp_restore = (restore_min, restore_max)
    
    return TreasureChest(
        position=position,
        hp_restore=hp_restore
    )


def check_level_complete(player_pos: GridCoordinate, door_pos: GridCoordinate) -> bool:
    """Check if player has reached the door."""
    return player_pos.x == door_pos.x and player_pos.y == door_pos.y


def spawn_monsters(count: int, game_map: GameMap) -> list[Monster]:
    """Spawn monsters at random floor positions."""
    from src.config.difficulty import MAX_MONSTERS_PER_LEVEL
    from src.repo.map_generator import generate_map
    
    max_monsters = min(count, MAX_MONSTERS_PER_LEVEL)
    monsters = []
    
    grid = game_map.grid
    width = game_map.width
    height = game_map.height
    
    for i in range(max_monsters):
        attempts = 0
        while attempts < 100:
            x = 2 + (i * 10) % (width - 4)
            y = 2 + (i * 7) % (height - 4)
            if grid[y][x] == TileType.FLOOR:
                monster = create_monster(GridCoordinate(x=x, y=y), 'easy')
                monsters.append(monster)
                break
            attempts += 1
    
    return monsters
