from collections import deque
from typing import List, Tuple


def is_valid_path_exists(
    grid: List[List], start: Tuple[int, int], end: Tuple[int, int]
) -> bool:
    """Check if there's a valid path from start to end avoiding walls."""
    if start == end:
        return True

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
                (nx, ny) not in visited):
                # Check if tile is not a wall (TileType.WALL has value "#")
                tile_value = grid[ny][nx]
                if hasattr(tile_value, 'value'):
                    # TileType enum
                    if tile_value.value != "#":
                        visited.add((nx, ny))
                        queue.append((nx, ny))
                elif tile_value != "#":
                    # Plain value
                    visited.add((nx, ny))
                    queue.append((nx, ny))

    return False
