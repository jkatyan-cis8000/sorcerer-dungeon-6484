import json
from pathlib import Path

from src.types.map import GameMap, GridCoordinate, TileType


def save_level(game_map: GameMap, filepath: str) -> None:
    grid_data = [[tile.value for tile in row] for row in game_map.grid]
    data = {
        'width': game_map.width,
        'height': game_map.height,
        'grid': grid_data
    }
    
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)


def load_level(filepath: str) -> GameMap:
    path = Path(filepath)
    
    with open(path, 'r') as f:
        data = json.load(f)
    
    grid = [[TileType(value) for value in row] for row in data['grid']]
    
    return GameMap(
        grid=grid,
        width=data['width'],
        height=data['height']
    )
