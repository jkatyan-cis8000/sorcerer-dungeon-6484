from src.types.entity import Player, Monster


def resolve_combat(player_hp: int, monster_attack: int) -> int:
    """Resolve combat and return new player HP after taking damage."""
    new_hp = player_hp - monster_attack
    return max(0, new_hp)
