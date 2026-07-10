import functools
import random

def one_more_time(celebrate):
    @functools.wraps(celebrate)
    def tonight(*args, **kwargs):
        while True:
            try:
                return celebrate(*args, **kwargs)
            except Exception:
                continue
    return tonight


@one_more_time
def celebrate():
    if random.random() < 0.9:
        raise InterruptedError("don't stop the dancing")
    return "so free"


if __name__ == "__main__":
    music_s_got_me_feeling = celebrate()
    assert music_s_got_me_feeling == "so free"
