BOARD_SIZE = 8


def solve_eight_queens():
    queen_columns = [-1] * BOARD_SIZE
    occupied_columns = set()
    occupied_down_diagonals = set()
    occupied_up_diagonals = set()

    def place_queen(row):
        if row == BOARD_SIZE:
            return True

        for column in range(BOARD_SIZE):
            down_diagonal = row - column
            up_diagonal = row + column
            if (
                column in occupied_columns
                or down_diagonal in occupied_down_diagonals
                or up_diagonal in occupied_up_diagonals
            ):
                continue

            queen_columns[row] = column
            occupied_columns.add(column)
            occupied_down_diagonals.add(down_diagonal)
            occupied_up_diagonals.add(up_diagonal)

            if place_queen(row + 1):
                return True

            queen_columns[row] = -1
            occupied_columns.remove(column)
            occupied_down_diagonals.remove(down_diagonal)
            occupied_up_diagonals.remove(up_diagonal)

        return False

    if place_queen(0):
        return queen_columns
    return None


def main():
    solution = solve_eight_queens()
    if solution is None:
        print("No solution exists.")
        return

    print("One solution to the 8-Queen Problem (Q = queen, . = empty):\n")
    for queen_column in solution:
        row = ["."] * BOARD_SIZE
        row[queen_column] = "Q"
        print(" ".join(row))


if __name__ == "__main__":
    main()