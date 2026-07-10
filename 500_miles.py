# The Proclaimers' pathfinding algorithm.

def haver(distance):  # da lat da (da lat da)
    return distance + 1  # havering to you

miles_walked = 0
goal = 500

while miles_walked < goal:
    miles_walked = haver(miles_walked)

print(f"I have walked {miles_walked} miles")

goal += 500  # and I would walk 500 more
while miles_walked < goal:
    miles_walked = haver(miles_walked)

print(f"And I have walked {miles_walked - 500} more")
assert miles_walked == 1000, "just to be the man who walked a thousand miles"
print("To fall down at your door")
