import os
import sys

from src.types.map import GameMap
from src.types.entity import Player, Monster
from src.types.game import GameState
from src.types.map import TileType

from src.config.settings import GRID_WIDTH, GRID_HEIGHT

from src.providers.input import get_direction_from_key

from src.service.movement import move_player

from src.runtime.state_manager import create_initial_state


class GameScreen:
    """Simple text-based screen buffer."""
    
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.buffer = [[' ' for _ in range(width)] for _ in range(height)]
    
    def clear(self) -> None:
        """Clear the screen buffer."""
        for y in range(self.height):
            for x in range(self.width):
                self.buffer[y][x] = ' '
    
    def draw(self) -> None:
        """Render the screen buffer to console."""
        os.system('cls' if os.name == 'nt' else 'clear')
        for row in self.buffer:
            print(''.join(row))
    
    def put_char(self, x: int, y: int, char: str) -> None:
        """Place a character at position."""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.buffer[y][x] = char


def render_game(screen: GameScreen, state: GameState) -> None:
    """Render the current game state to the screen."""
    screen.clear()
    
    map_width = state.map.width
    map_height = state.map.height
    
    for y in range(map_height):
        for x in range(map_width):
            tile = state.map.grid[y][x]
            if tile == TileType.WALL:
                screen.put_char(x, y, '#')
            elif tile == TileType.FLOOR:
                screen.put_char(x, y, '.')
            elif tile == TileType.DOOR:
                screen.put_char(x, y, 'D')
            elif tile == TileType.START:
                screen.put_char(x, y, 'S')
            elif tile == TileType.CHEST:
                screen.put_char(x, y, '$')
    
    for monster in state.monsters:
        screen.put_char(monster.position.x, monster.position.y, 'M')
    
    screen.put_char(state.player.position.x, state.player.position.y, '@')
    
    screen.put_char(0, map_height, f"Level: {state.current_level} | HP: {state.player.hp}/{state.player.max_hp}")


def handle_input(key: str, state: GameState) -> None:
    """Process player input and update state."""
    direction = get_direction_from_key(key)
    if direction is None:
        return
    
    new_pos = move_player(state.player, direction, state.map)
    if new_pos is None:
        return
    
    new_x, new_y = new_pos
    state.player.position.x = new_x
    state.player.position.y = new_y
    
    for i, monster in enumerate(state.monsters):
        if (monster.position.x, monster.position.y) == (new_x, new_y):
            state.monsters.pop(i)
            break
    
    chest_pos = state.treasures[0].position if state.treasures else None
    if chest_pos and (chest_pos.x, chest_pos.y) == (new_x, new_y):
        state.treasures.clear()
    
    door_pos = _find_door_position(state.map)
    if door_pos and (door_pos.x, door_pos.y) == (new_x, new_y):
        print("Level complete!")
        sys.exit(0)


def _find_door_position(game_map: GameMap) -> GridCoordinate | None:
    """Find the door position in the map."""
    for y in range(game_map.height):
        for x in range(game_map.width):
            if game_map.grid[y][x] == TileType.DOOR:
                return GridCoordinate(x=x, y=y)
    return None


def run_game() -> None:
    """Main game loop."""
    state = create_initial_state()
    screen = GameScreen(GRID_WIDTH + 10, GRID_HEIGHT + 5)
    
    while True:
        render_game(screen, state)
        
        try:
            key = input("Move (WASD): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        
        if key == 'q':
            break
        
        handle_input(key, state)
