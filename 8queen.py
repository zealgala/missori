# 17. 8-Queens Problem (backtracking)
# Works for any board size N. Use 8 for the classic problem.
# queens[row] = column of the queen placed in that row.


def is_safe(queens, row, col):
    for r in range(row):
        c = queens[r]
        if c == col:
            return False
        if abs(c - col) == abs(r - row):
            return False
    return True


def solve(queens, row, n, solutions):
    if row == n:
        solutions.append(queens[:])
        return
    for col in range(n):
        if is_safe(queens, row, col):
            queens.append(col)
            solve(queens, row + 1, n, solutions)
            queens.pop()


def print_board(queens, n):
    for row in range(n):
        line = ""
        for col in range(n):
            if queens[row] == col:
                line = line + "Q "
            else:
                line = line + ". "
        print(line)
    print()


n = int(input("Board size N (8 for 8-Queens): "))
solutions = []
solve([], 0, n, solutions)
print("Total solutions:", len(solutions))
if len(solutions) > 0:
    show = int(input("How many solutions do you want to see? "))
    for i in range(min(show, len(solutions))):
        print("Solution", i + 1)
        print_board(solutions[i], n)
