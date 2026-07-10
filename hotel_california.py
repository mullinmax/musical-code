import atexit

guest_registry = []  # such a lovely place

class HotelCalifornia:
    """Plenty of room at the Hotel California, any time of year."""

    def __init__(self, guest):
        self.guest = guest
        self.mind = "tiffany-twisted"
        guest_registry.append(self)
        print(f"Welcome to the Hotel California, {self.guest}.")

    def check_out(self):
        # You can check out any time you like...
        print(f"{self.guest} checks out at the night man's desk.")
        return self

    def leave(self):
        raise PermissionError("...but you can never leave!")

    def __del__(self):
        # Relax, said the night man. We are programmed to receive.
        print(f"{self.guest} runs for the door... and finds the passage back.")
        guest_registry.append(self)  # resurrected: never actually collected


if __name__ == "__main__":
    room = HotelCalifornia("a weary traveler")
    room.check_out()
    try:
        room.leave()
    except PermissionError as e:
        print(e)
    del room  # __del__ fires, but the registry keeps the reference alive
    print(f"Guests still in the hotel: {len(guest_registry)}")
