ring = []
ring.append(ring)

def fell_into(ring, flames=1):
    if flames > 9:
        return "burns, burns, burns"
    return fell_into(ring[0], flames + 1)  # down, down, down / higher


if __name__ == "__main__":
    assert ring[0][0][0] is ring
    fell_into(ring)
