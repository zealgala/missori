# 13. Block World using Hill Climbing
# Blocks are in stacks. Type each stack from bottom to top. Press Enter for an empty stack.
# Only the top block of a stack can be moved, onto the top of another stack.
# Heuristic: a block gets +height if everything under it is already correct, else -height.
# Sample input:
#   Number of stacks: 3
#   Start stack 1: A B
#   Start stack 2: C
#   Start stack 3: (just press Enter)
#   Goal stack 1: C B
#   Goal stack 2: A
#   Goal stack 3: (just press Enter)


def get_blocks(state):
    blocks = []
    for stack in state:
        for block in stack:
            blocks.append(block)
    blocks.sort()
    return blocks


def make_support(goal):
    support = {}
    for stack in goal:
        for i in range(len(stack)):
            support[stack[i]] = stack[:i]
    return support


def score(state, support):
    total = 0
    for stack in state:
        for i in range(len(stack)):
            if stack[:i] == support[stack[i]]:
                total = total + i + 1
            else:
                total = total - i - 1
    return total


def get_neighbours(state):
    neighbours = []
    for i in range(len(state)):
        for j in range(len(state)):
            if i != j and len(state[i]) > 0:
                new_state = [stack[:] for stack in state]
                block = new_state[i].pop()
                new_state[j].append(block)
                neighbours.append(new_state)
    return neighbours


def hill_climbing(start, goal):
    support = make_support(goal)
    best_possible = score(goal, support)
    current = start
    current_score = score(current, support)
    step = 0
    print("Start state (score", current_score, ")")
    for i in range(len(current)):
        print("  Stack", i + 1, ":", current[i])
    while current_score < best_possible:
        best_state = None
        best_score = current_score
        for neighbour in get_neighbours(current):
            neighbour_score = score(neighbour, support)
            if neighbour_score > best_score:
                best_score = neighbour_score
                best_state = neighbour
        if best_state is None:
            print("Stuck at a local maximum. Hill climbing cannot go further")
            return
        current = best_state
        current_score = best_score
        step = step + 1
        print("Step", step, "(score", current_score, ")")
        for i in range(len(current)):
            print("  Stack", i + 1, ":", current[i])
    print("Goal reached in", step, "steps")


count = int(input("Number of stacks: "))
start = [input("Start stack " + str(i + 1) + ": ").split() for i in range(count)]
goal = [input("Goal stack " + str(i + 1) + ": ").split() for i in range(count)]

if get_blocks(start) != get_blocks(goal):
    print("Start and goal must have the same blocks")
else:
    hill_climbing(start, goal)
