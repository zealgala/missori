# 7. Min-Max Algorithm
# The game tree is complete: every node has the same number of children.
# The leaf values are typed left to right. MAX plays at the root.
# Sample input:
#   Branching factor: 2
#   Depth: 3
#   Leaf values (8 numbers): 3 5 6 9 1 2 0 -1


def minimax(depth, index, is_max, leaves, branching, max_depth):
    if depth == max_depth:
        return leaves[index]
    values = []
    for k in range(branching):
        child = index * branching + k
        value = minimax(depth + 1, child, not is_max, leaves, branching, max_depth)
        values.append(value)
    if is_max:
        return max(values)
    return min(values)


def best_first_move(leaves, branching, max_depth):
    best_move = 0
    best_value = minimax(1, 0, False, leaves, branching, max_depth)
    for k in range(1, branching):
        value = minimax(1, k, False, leaves, branching, max_depth)
        if value > best_value:
            best_value = value
            best_move = k
    return best_move


branching = int(input("Branching factor: "))
max_depth = int(input("Depth: "))
total = branching ** max_depth
leaves = [int(word) for word in input("Leaf values (" + str(total) + " numbers): ").split()]

if len(leaves) != total:
    print("You must enter exactly", total, "numbers")
else:
    value = minimax(0, 0, True, leaves, branching, max_depth)
    move = best_first_move(leaves, branching, max_depth)
    print("Value of the root (MAX):", value)
    print("Best first move: child number", move + 1)
