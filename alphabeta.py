# 15. Alpha-Beta Pruning
# The game tree is complete: every node has the same number of children.
# The leaf values are typed left to right. MAX plays at the root.
# Sample input:
#   Branching factor: 2
#   Depth: 3
#   Leaf values (8 numbers): 3 5 6 9 1 2 0 -1


def alphabeta(depth, index, is_max, alpha, beta, leaves, branching, max_depth, stats):
    if depth == max_depth:
        stats["leaves"] = stats["leaves"] + 1
        return leaves[index]
    if is_max:
        best = float("-inf")
    else:
        best = float("inf")
    for k in range(branching):
        child = index * branching + k
        value = alphabeta(depth + 1, child, not is_max, alpha, beta, leaves, branching, max_depth, stats)
        if is_max:
            if value > best:
                best = value
            if best > alpha:
                alpha = best
        else:
            if value < best:
                best = value
            if best < beta:
                beta = best
        if alpha >= beta:
            if k < branching - 1:
                message = "Pruned: at depth " + str(depth) + " node " + str(index)
                message = message + " the children after child " + str(k + 1) + " are skipped"
                message = message + " (alpha=" + str(alpha) + ", beta=" + str(beta) + ")"
                stats["messages"].append(message)
            break
    return best


branching = int(input("Branching factor: "))
max_depth = int(input("Depth: "))
total = branching ** max_depth
leaves = [int(word) for word in input("Leaf values (" + str(total) + " numbers): ").split()]

if len(leaves) != total:
    print("You must enter exactly", total, "numbers")
else:
    stats = {"leaves": 0, "messages": []}
    value = alphabeta(0, 0, True, float("-inf"), float("inf"), leaves, branching, max_depth, stats)
    print("Value of the root (MAX):", value)
    print("Leaves looked at:", stats["leaves"], "out of", total)
    for message in stats["messages"]:
        print(message)
