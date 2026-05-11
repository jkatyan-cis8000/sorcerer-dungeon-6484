import random
from collections import deque
from typing import List, Tuple

from src.config.settings import GRID_WIDTH, GRID_HEIGHT
from src.types.map import GameMap, GridCoordinate, TileType


def _generate_flood_fill_map(width: int, height: int) -> list[list[TileType]]:
    grid = [[TileType.WALL for _ in range(width)] for _ in range(height)]
    
    start_x, start_y = 1, 1
    grid[start_y][start_x] = TileType.START
    
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    
    stack = [(start_x, start_y)]
    visited = set([(start_x, start_y)])
    
    while stack:
        x, y = stack[-1]
        
        random.shuffle(directions)
        found = False
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if (0 < nx < width - 1 and 0 < ny < height - 1 and 
                (nx, ny) not in visited):
                visited.add((nx, ny))
                grid[ny][nx] = TileType.FLOOR
                grid[y + dy // 2][x + dx // 2] = TileType.FLOOR
                stack.append((nx, ny))
                found = True
                break
        
        if not found:
            stack.pop()
    
    return grid


def _add_door_and_chest(grid: list[list[TileType]]) -> tuple[GridCoordinate, GridCoordinate]:
    height = len(grid)
    width = len(grid[0])
    
    door_x, door_y = width - 2, height - 2
    while grid[door_y][door_x] == TileType.WALL:
        door_x -= 1
    
    grid[door_y][door_x] = TileType.DOOR
    door_pos = GridCoordinate(x=door_x, y=door_y)
    
    chest_x, chest_y = 2, height - 3
    while grid[chest_y][chest_x] == TileType.WALL:
        chest_x += 1
    
    grid[chest_y][chest_x] = TileType.CHEST
    chest_pos = GridCoordinate(x=chest_x, y=chest_y)
    
    return door_pos, chest_pos


def _is_valid_path_exists(
    grid: List[List[TileType]], start: Tuple[int, int], end: Tuple[int, int]
) -> bool:
    if grid[start[1]][start[0]] == "#" or grid[end[1]][end[0]] == "#":
        return False
    
    height = len(grid)
    width = len(grid[0]) if height > 0 else 0
    
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        x, y = queue.popleft()
        
        if (x, y) == end:
            return True
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if (0 <= nx < width and 0 <= ny < height and
                (nx, ny) not in visited and
                grid[ny][nx] != "#"):
                visited.add((nx, ny))
                queue.append((nx, ny))
    
    return False


def generate_map(width: int = GRID_WIDTH, height: int = GRID_HEIGHT) -> GameMap:
    grid = _generate_flood_fill_map(width, height)
    
    start_pos = GridCoordinate(x=1, y=1)
    door_pos, _ = _add_door_and_chest(grid)
    
    while not _is_valid_path_exists(grid, (start_pos.x, start_pos.y), (door_pos.x, door_pos.y)):
        grid = _generate_flood_fill_map(width, height)
        door_pos, _ = _add_door_and_chest(grid)
    
    return GameMap(grid=grid, width=width, height=height)
