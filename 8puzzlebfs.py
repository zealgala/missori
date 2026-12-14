# 4. 8-Puzzle using BFS
# Write the board as 9 numbers, row by row. 0 is the blank.
# Sample input:
#   Start state: 1 2 3 4 0 6 7 5 8
#   Goal state:  1 2 3 4 5 6 7 8 0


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


def bfs(start, goal):
    parent = {start: None}
    queue = [start]
    head = 0
    while head < len(queue):
        state = queue[head]
        head = head + 1
        if state == goal:
            return parent
        for next_state in get_next_states(state):
            if next_state not in parent:
                parent[next_state] = state
                queue.append(next_state)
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
    parent = bfs(start, goal)
    path = get_path(parent, goal)
    print("Solved in", len(path) - 1, "moves")
    print()
    for state in path:
        print_board(state)
