import sys

# Love is a burning thing, and it makes a fiery ring.
ring = ["🔥"] * 8  # bound by wild desire
ring_of_fire = [ring, ring[::-1]]
ring_of_fire.append(ring_of_fire)  # the ring is circular: it contains itself

def fall(depth=1):
    """I fell into a burning ring of fire.
    I went down, down, down, and the flames went higher."""
    flames = "🔥" * depth
    print(f"down {' ' * depth}{flames}")
    if depth < 10:  # and it burns, burns, burns
        fall(depth + 1)  # the flames (stack frames) go higher
    else:
        print("the ring of fire, the ring of fire")

if __name__ == "__main__":
    sys.setrecursionlimit(50)  # the taste of love is sweet, but bounded
    fall()
    assert ring_of_fire[2] is ring_of_fire  # you can never escape the ring
