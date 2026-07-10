import random

class PokerFace:
    """Can't read my, can't read my, no he can't read my poker face."""

    def __init__(self):
        self.__hand = random.choice(
            ["royal flush", "pair of deuces", "absolutely nothing"]
        )  # I'm bluffin' with my muffin

    def __repr__(self):
        return "PokerFace(???)"

    def __str__(self):
        return "p-p-p-poker face, p-p-poker face"

    def __eq__(self, other):
        return NotImplemented  # she's got to love nobody

    def __bool__(self):
        return random.choice([True, False])  # I won't tell you that I love you

    @property
    def hand(self):
        raise AttributeError("Can't read my poker face")


if __name__ == "__main__":
    her = PokerFace()
    print(repr(her))   # PokerFace(???)
    print(her)         # p-p-p-poker face
    try:
        print(her.hand)
    except AttributeError as e:
        print(e)
    print("Russian roulette is not the same without a gun:", bool(her))
