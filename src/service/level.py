from src.config.settings import MAX_PLAYER_HP
from src.repo.map_generator import generate_map
from src.types.entity import Player, Monster, TreasureChest
from src.types.map import GameMap, GridCoordinate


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
    from src.config.settings import HP_RESTORE_RANGE
    from src.repo.level_loader import save_level, load_level
    
    restore_min, restore_max = HP_RESTORE_RANGE
    hp_restore = (restore_min, restore_max)
    
    return TreasureChest(
        position=position,
        hp_restore=hp_restore
    )


def create_level(level_num: int = 1) -> tuple[GameMap, Player, list[Monster], TreasureChest]:
    game_map = generate_map()
    player = create_player()
    
    monsters = [
        create_monster(GridCoordinate(x=10, y=10), 'easy'),
        create_monster(GridCoordinate(x=20, y=15), 'medium'),
        create_monster(GridCoordinate(x=30, y=20), 'hard')
    ]
    
    chest = create_chest(GridCoordinate(x=78, y=78))
    
    return game_map, player, monsters, chest
