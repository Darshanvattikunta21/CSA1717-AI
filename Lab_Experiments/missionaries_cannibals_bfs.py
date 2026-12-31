from collections import deque


TOTAL = 3
INITIAL_STATE = (3, 3, "Left")
GOAL_STATE = (0, 0, "Right")
BOAT_MOVES = ((2, 0), (0, 2), (1, 0), (0, 1), (1, 1))


def is_valid(state: tuple[int, int, str]) -> bool:
    missionaries_left, cannibals_left, _boat_side = state
    missionaries_right = TOTAL - missionaries_left
    cannibals_right = TOTAL - cannibals_left

    if not (
        0 <= missionaries_left <= TOTAL
        and 0 <= cannibals_left <= TOTAL
        and state[2] in ("Left", "Right")
    ):
        return False

    left_is_safe = missionaries_left == 0 or missionaries_left >= cannibals_left
    right_is_safe = missionaries_right == 0 or missionaries_right >= cannibals_right
    return left_is_safe and right_is_safe


def solve_missionaries_cannibals() -> list[tuple[int, int, str]] | None:
    queue = deque([INITIAL_STATE])
    parents: dict[
        tuple[int, int, str], tuple[int, int, str] | None
    ] = {INITIAL_STATE: None}

    while queue:
        missionaries_left, cannibals_left, boat_side = queue.popleft()
        current = (missionaries_left, cannibals_left, boat_side)

        if current == GOAL_STATE:
            path = []
            while current is not None:
                path.append(current)
                current = parents[current]
            return list(reversed(path))

        direction = -1 if boat_side == "Left" else 1
        next_boat_side = "Right" if boat_side == "Left" else "Left"
        for missionaries, cannibals in BOAT_MOVES:
            next_state = (
                missionaries_left + direction * missionaries,
                cannibals_left + direction * cannibals,
                next_boat_side,
            )
            if is_valid(next_state) and next_state not in parents:
                parents[next_state] = current
                queue.append(next_state)

    return None


def main() -> None:
    path = solve_missionaries_cannibals()
    if path is None:
        print("No Solution")
        return

    print("Solution path (missionaries left, cannibals left, boat):")
    for state in path:
        print(state)


if __name__ == "__main__":
    main()
