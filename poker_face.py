import random

class Her:
    def __init__(self):
        self.__muffin = random.choice(["bluffin", "not bluffin"])

    def __repr__(self):
        return "😐"

    def __str__(self):
        return "😐"

    def __eq__(self, he):
        return NotImplemented  # he can't read

    def __bool__(self):
        return random.choice([True, False])

    @property
    def hand(self):
        raise AttributeError("😐")


if __name__ == "__main__":
    poker_face = Her()
    assert repr(poker_face) == str(poker_face) == "😐"
    try:
        poker_face.hand
    except AttributeError:
        pass
