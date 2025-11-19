from typing import Callable


class Prize:
    def __init__(
        self, name: str, keys: list[str], fn: Callable[[str, list[str]], bool]
    ):
        self.name = name
        self.keys = keys
        self.fn = fn

    def is_won(self, number):
        return self.fn(number, self.keys)

    def __str__(self):
        return f"{self.name} ({', '.join(self.keys)})"


# hard-coded for testing (from 2025-11-01)
prizes: list[Prize] = [
    Prize("รางวัลที่ 1", ["345898"], lambda n, ks: n in ks),
    Prize(
        "รางวัลเลขหน้า 3 ตัว",
        ["328", "449"],
        lambda n, ks: n[:3] in ks,
    ),
    Prize(
        "รางวัลเลขท้าย 3 ตัว",
        ["111", "690"],
        lambda n, ks: n[-3:] in ks,
    ),
    Prize(
        "รางวัลเลขท้าย 2 ตัว",
        ["87"],
        lambda n, ks: n[-2:] in ks,
    ),
]


def check_and_format(number: str) -> str:
    global prizes
    prize_won = [prize for prize in prizes if prize.is_won(number)]
    if len(prize_won) == 0:
        return f"Your number {number} did not win any prizes."
    return f"Your number {number} won {' and '.join([str(p) for p in prize_won])}"


def list_all_prizes() -> str:
    global prizes
    return "\n".join(f"- {prize.name}: {', '.join(prize.keys)}" for prize in prizes)
