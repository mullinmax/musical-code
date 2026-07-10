tommy_and_gina = 0.0
there = 1.0

def prayer(position):
    return position + (there - position) / 2

while tommy_and_gina < there:
    tommy_and_gina = prayer(tommy_and_gina)
    halfway_there = True

# whether we make it or not
assert tommy_and_gina == there or halfway_there
