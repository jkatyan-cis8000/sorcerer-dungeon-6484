from src.types.game import GameState
from src.types.entity import Player, Monster, TreasureChest
from src.types.map import GameMap, GridCoordinate, TileType
from src.config.settings import MAX_PLAYER_HP, GRID_WIDTH, GRID_HEIGHT
from src.config.difficulty import MAX_MONSTERS_PER_LEVEL, MONSTER_STATS
from src.repo.map_generator import generate_map


def create_initial_state() -> GameState:
    """Create initial game state for level 1."""
    game_map = generate_map()
    
    player = Player(
        position=GridCoordinate(x=1, y=1),
        hp=MAX_PLAYER_HP,
        max_hp=MAX_PLAYER_HP
    )
    
    monsters = [
        Monster(
            position=GridCoordinate(x=10, y=10),
            hp=MONSTER_STATS['easy']['hp'],
            attack=MONSTER_STATS['easy']['attack']
        ),
        Monster(
            position=GridCoordinate(x=30, y=20),
            hp=MONSTER_STATS['medium']['hp'],
            attack=MONSTER_STATS['medium']['attack']
        ),
        Monster(
            position=GridCoordinate(x=50, y=30),
            hp=MONSTER_STATS['hard']['hp'],
            attack=MONSTER_STATS['hard']['attack']
        )
    ]
    
    treasure_chest = TreasureChest(
        position=GridCoordinate(x=78, y=78),
        hp_restore=(20, 30)
    )
    
    return GameState(
        current_level=1,
        player=player,
        map=game_map,
        monsters=monsters,
        treasures=[treasure_chest]
    )
