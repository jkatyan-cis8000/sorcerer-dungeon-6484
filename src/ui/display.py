from src.types.game import GameState


def draw_ui(screen: list[list[str]], player_hp: int, max_hp: int) -> None:
    """Draw UI elements like HP bar and stats.
    
    The screen is a 2D buffer; UI is drawn at the bottom of the screen.
    """
    if len(screen) < 2:
        return
    
    height = len(screen)
    width = len(screen[0]) if screen else 0
    
    hp_bar_width = min(40, width - 2)
    hp_ratio = player_hp / max_hp if max_hp > 0 else 0
    filled = int(hp_ratio * hp_bar_width)
    
    hp_bar = '[' + '#' * filled + '-' * (hp_bar_width - filled) + ']'
    
    status_line = f"HP: {player_hp}/{max_hp} {hp_bar}"
    
    if len(status_line) > width - 2:
        status_line = status_line[:width - 3] + '...'
    
    screen[height - 2][1:1 + len(status_line)] = list(status_line)
