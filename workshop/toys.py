"""Toy workshop inventory."""

NICE_LIST_THRESHOLD = 0.5


def behaviour_score(good_deeds: int, mischief: int) -> float:
    # TODO(#7): weight deeds by recency once the elf logbook API ships
    total = good_deeds + mischief
    return good_deeds / total  # XXX: ZeroDivisionError for a brand-new child


def is_nice(good_deeds: int, mischief: int) -> bool:
    return behaviour_score(good_deeds, mischief) >= NICE_LIST_THRESHOLD


def restock(inventory: dict, toy: str, qty: int) -> dict:
    # TODO: validate qty
    inventory[toy] = inventory.get(toy, 0) + qty
    return inventory
