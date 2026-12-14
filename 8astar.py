# 6. 8-Puzzle using A* (heuristic = Manhattan distance)
# Write the board as 9 numbers, row by row. 0 is the blank.
# Sample input:
#   Start state: 2 8 3 1 6 4 7 0 5
#   Goal state:  1 2 3 8 0 4 7 6 5


def is_valid(state):
    return sorted(state) == list("012345678")


def count_inversions(state):
    tiles = []
    for tile in state:
        if tile != "0":
            tiles.append(tile)
    count = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                count = count + 1
    return count


def is_solvable(start, goal):
    return count_inversions(start) % 2 == count_inversions(goal) % 2


def swap_tiles(state, i, j):
    tiles = list(state)
    temp = tiles[i]
    tiles[i] = tiles[j]
    tiles[j] = temp
    return "".join(tiles)


def get_next_states(state):
    blank = state.index("0")
    row = blank // 3
    col = blank % 3
    result = []
    if row > 0:
        result.append(swap_tiles(state, blank, blank - 3))
    if row < 2:
        result.append(swap_tiles(state, blank, blank + 3))
    if col > 0:
        result.append(swap_tiles(state, blank, blank - 1))
    if col < 2:
        result.append(swap_tiles(state, blank, blank + 1))
    return result


def manhattan(state, goal):
    total = 0
    for i in range(9):
        tile = state[i]
        if tile != "0":
            j = goal.index(tile)
            total = total + abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
    return total


def astar(start, goal):
    # each item in open_list is [f, g, state]
    open_list = [[manhattan(start, goal), 0, start]]
    parent = {start: None}
    best_g = {start: 0}
    closed = {}
    while len(open_list) > 0:
        best = min(range(len(open_list)), key=lambda i: open_list[i][0])
        item = open_list.pop(best)
        g = item[1]
        state = item[2]
        if state == goal:
            return parent
        if state not in closed:
            closed[state] = True
            for next_state in get_next_states(state):
                new_g = g + 1
                if next_state not in best_g or new_g < best_g[next_state]:
                    best_g[next_state] = new_g
                    parent[next_state] = state
                    new_f = new_g + manhattan(next_state, goal)
                    open_list.append([new_f, new_g, next_state])
    return None


def get_path(parent, goal):
    path = []
    state = goal
    while state is not None:
        path.append(state)
        state = parent[state]
    path.reverse()
    return path


def print_board(state):
    text = state.replace("0", "_")
    for r in range(3):
        row = text[r * 3:r * 3 + 3]
        print(row[0], row[1], row[2])
    print()


start = "".join(input("Start state (9 numbers): ").split())
goal = "".join(input("Goal state (9 numbers): ").split())

if not is_valid(start) or not is_valid(goal):
    print("Enter each number from 0 to 8 exactly once")
elif not is_solvable(start, goal):
    print("This puzzle cannot be solved")
else:
    parent = astar(start, goal)
    path = get_path(parent, goal)
    print("Solved in", len(path) - 1, "moves")
    print()
    for state in path:
        print_board(state)
