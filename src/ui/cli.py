from src.runtime.game_loop import run_game


def main() -> None:
    """Entry point for the CLI game."""
    print("Welcome to Sorcerer's Dungeon!")
    print("Controls: WASD to move, Q to quit")
    print("Goal: Reach the door (D) to complete the level")
    print()
    run_game()


if __name__ == '__main__':
    main()
