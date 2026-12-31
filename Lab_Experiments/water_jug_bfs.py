from collections import deque
from math import gcd


def solve_water_jug(
    capacity1: int, capacity2: int, target: int
) -> list[tuple[int, int]] | None:
    if capacity1 <= 0 or capacity2 <= 0:
        raise ValueError("Jug capacities must be positive integers.")
    if target < 0:
        raise ValueError("The target amount cannot be negative.")
    if target == 0:
        return [(0, 0)]
    if target > max(capacity1, capacity2) or target % gcd(capacity1, capacity2):
        return None

    start = (0, 0)
    queue = deque([start])
    parents: dict[
        tuple[int, int], tuple[tuple[int, int], str] | None
    ] = {start: None}

    while queue:
        jug1, jug2 = queue.popleft()
        current = (jug1, jug2)
        if jug1 == target or jug2 == target:
            path = []
            while current is not None:
                path.append(current)
                parent = parents[current]
                current = parent[0] if parent is not None else None
            return list(reversed(path))

        pour_1_to_2 = min(jug1, capacity2 - jug2)
        pour_2_to_1 = min(jug2, capacity1 - jug1)
        successors = (
            ((capacity1, jug2), "Fill Jug 1"),
            ((jug1, capacity2), "Fill Jug 2"),
            ((0, jug2), "Empty Jug 1"),
            ((jug1, 0), "Empty Jug 2"),
            ((jug1 - pour_1_to_2, jug2 + pour_1_to_2), "Pour Jug 1 into Jug 2"),
            ((jug1 + pour_2_to_1, jug2 - pour_2_to_1), "Pour Jug 2 into Jug 1"),
        )

        for next_state, _action in successors:
            if next_state not in parents:
                parents[next_state] = (current, _action)
                queue.append(next_state)

    return None


def main() -> None:
    try:
        capacity1 = int(input("Enter the capacity of Jug 1: "))
        capacity2 = int(input("Enter the capacity of Jug 2: "))
        target = int(input("Enter the target amount: "))
        path = solve_water_jug(capacity1, capacity2, target)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    if path is None:
        print("No Solution")
        return

    print("Solution path (Jug 1, Jug 2):")
    for state in path:
        print(state)


if __name__ == "__main__":
    main()
