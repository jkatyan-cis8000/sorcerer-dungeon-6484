from src.config.settings import HP_RESTORE_RANGE


def restore_health(current_hp: int, max_hp: int) -> int:
    """Restore health from treasure chest, adding 20-30 HP points."""
    restore_min, restore_max = HP_RESTORE_RANGE
    import random
    restore_amount = random.randint(restore_min, restore_max)
    new_hp = min(max_hp, current_hp + restore_amount)
    return new_hp
