import functools
import random

def one_more_time(func):
    """Daft Punk retry policy: if it fails, you always get one more time.
    (Celebration is mandatory.)"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        attempts = 1
        while True:
            try:
                result = func(*args, **kwargs)
                print("Celebrate and dance so free!")
                return result
            except Exception:
                attempts += 1
                print(f"One more time (attempt {attempts})")
                # music's got me feeling so free: no max retries, ever

    return wrapper


@one_more_time
def party():
    if random.random() < 0.7:
        raise RuntimeError("the feeling's not right yet")
    return "we're gonna celebrate"


if __name__ == "__main__":
    print(party())
    print("Oh yeah, alright, don't stop the dancing.")
