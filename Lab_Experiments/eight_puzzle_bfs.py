from collections import deque


GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)
INITIAL_STATE = (1, 2, 3, 4, 0, 6, 7, 5, 8)
BOARD_WIDTH = 3


def get_neighbors(state):
    blank_index = state.index(0)
    blank_row, blank_column = divmod(blank_index, BOARD_WIDTH)
    possible_moves = (
        (-1, 0, "up"),
        (1, 0, "down"),
        (0, -1, "left"),
        (0, 1, "right"),
    )

    for row_change, column_change, move_name in possible_moves:
        new_row = blank_row + row_change
        new_column = blank_column + column_change
        if 0 <= new_row < BOARD_WIDTH and 0 <= new_column < BOARD_WIDTH:
            new_index = new_row * BOARD_WIDTH + new_column
            next_state = list(state)
            next_state[blank_index], next_state[new_index] = (
                next_state[new_index],
                next_state[blank_index],
            )
            yield tuple(next_state), move_name


def solve_puzzle(initial_state):
    if len(initial_state) != BOARD_WIDTH * BOARD_WIDTH or set(initial_state) != set(range(9)):
        raise ValueError("The puzzle must contain each number from 0 to 8 exactly once.")

    frontier = deque([initial_state])
    parents = {initial_state: None}
    moves_used = {}

    while frontier:
        current_state = frontier.popleft()
        if current_state == GOAL_STATE:
            path = []
            while current_state is not None:
                path.append((current_state, moves_used.get(current_state)))
                parent = parents[current_state]
                current_state = parent
            path.reverse()
            return path

        for next_state, move_name in get_neighbors(current_state):
            if next_state not in parents:
                parents[next_state] = current_state
                moves_used[next_state] = move_name
                frontier.append(next_state)

    return None


def display_state(state):
    for row in range(BOARD_WIDTH):
        values = state[row * BOARD_WIDTH : (row + 1) * BOARD_WIDTH]
        print(" ".join(str(value) if value != 0 else "_" for value in values))


def main():
    solution = solve_puzzle(INITIAL_STATE)
    if solution is None:
        print("No solution exists for the given initial state.")
        return

    print(f"Solution found in {len(solution) - 1} moves:\n")
    for step, (state, move_name) in enumerate(solution):
        if step == 0:
            print("Initial state:")
        else:
            print(f"Move {step}: blank moves {move_name}:")
        display_state(state)
        print()


if __name__ == "__main__":
    main()