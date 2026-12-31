def clean_rooms(rooms: dict[str, str], start_room: str) -> dict[str, str]:
    if not rooms:
        raise ValueError("The environment must contain at least one room.")
    if start_room not in rooms:
        raise ValueError("The starting room must exist in the environment.")
    if any(status not in ("Clean", "Dirty") for status in rooms.values()):
        raise ValueError("Each room status must be 'Clean' or 'Dirty'.")

    final_rooms = rooms.copy()
    visit_order = [start_room] + [room for room in rooms if room != start_room]
    current_room = start_room

    for room in visit_order:
        if room != current_room:
            print(f"Move from Room {current_room} to Room {room}.")
            current_room = room
        if final_rooms[current_room] == "Dirty":
            print(f"Room {current_room} is dirty. Clean it.")
            final_rooms[current_room] = "Clean"
        else:
            print(f"Room {current_room} is already clean.")

    return final_rooms


def main() -> None:
    rooms = {"A": "Dirty", "B": "Dirty"}
    start_room = "A"

    print(f"Initial room states: {rooms}")
    print(f"Vacuum starts in Room {start_room}.")
    final_rooms = clean_rooms(rooms, start_room)
    print(f"Final room states: {final_rooms}")


if __name__ == "__main__":
    main()
