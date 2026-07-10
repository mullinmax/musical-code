registry = []

class HotelCalifornia:
    def __init__(self, guest):
        self.guest = guest
        registry.append(self)

    def check_out(self):
        return True  # any time you like

    def leave(self):
        raise PermissionError

    def __del__(self):
        registry.append(self)


if __name__ == "__main__":
    room = HotelCalifornia("you")
    assert room.check_out()
    try:
        room.leave()
    except PermissionError:
        pass
    del room
    assert registry, "such a lovely place"
