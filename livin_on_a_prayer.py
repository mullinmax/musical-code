# Tommy and Gina, halfway there by Zeno's paradox.
# Each step covers half the remaining distance, so mathematically
# they are *always* halfway there -- only float precision saves them.

distance_to_go = 1.0
steps = 0

while distance_to_go > 0:
    distance_to_go /= 2          # take my hand, we'll make it I swear
    steps += 1
    print("Woah, we're halfway there")
    print("Woah, livin' on a prayer")
    if distance_to_go + 1.0 == 1.0:  # denormal territory: close enough for love
        distance_to_go = 0.0

print(f"\nMade it -- but only because IEEE 754 gave up after {steps} halvings.")
print("It doesn't make a difference if we make it or not.")
