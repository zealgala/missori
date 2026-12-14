# 9. Partial-Order Planning
# Each action has a name, preconditions and effects.
# In effects, write -X to mean the action deletes X.
# Sample input (shoes and socks):
#   Initial state: (just press Enter for empty)
#   Goal: LeftShoeOn RightShoeOn
#   Number of actions: 4
#   Action 1 name: LeftSock    preconditions: (empty)       effects: LeftSockOn
#   Action 2 name: RightSock   preconditions: (empty)       effects: RightSockOn
#   Action 3 name: LeftShoe    preconditions: LeftSockOn    effects: LeftShoeOn
#   Action 4 name: RightShoe   preconditions: RightSockOn   effects: RightShoeOn


def split_effects(words):
    adds = []
    deletes = []
    for word in words:
        if word[0] == "-":
            deletes.append(word[1:])
        else:
            adds.append(word)
    return [adds, deletes]


def has_path(orders, a, b):
    stack = [a]
    seen = []
    while len(stack) > 0:
        node = stack.pop()
        if node == b:
            return True
        if node not in seen:
            seen.append(node)
            for order in orders:
                if order[0] == node:
                    stack.append(order[1])
    return False


def can_add_order(orders, a, b):
    if a == b:
        return False
    return not has_path(orders, b, a)


def add_order(orders, a, b):
    if [a, b] not in orders:
        orders.append([a, b])


def find_old_step(cond, need, steps, orders, library):
    for step in steps:
        if step != need and cond in library[step][1]:
            if can_add_order(orders, step, need):
                return step
    return None


def find_new_action(cond, steps, library):
    for name in library:
        if name not in steps and cond in library[name][1]:
            return name
    return None


def fix_threats(steps, orders, links, library):
    for link in links:
        producer = link[0]
        cond = link[1]
        consumer = link[2]
        for step in steps:
            if step != producer and step != consumer and cond in library[step][2]:
                if has_path(orders, step, producer) or has_path(orders, consumer, step):
                    pass
                elif can_add_order(orders, step, producer):
                    add_order(orders, step, producer)
                elif can_add_order(orders, consumer, step):
                    add_order(orders, consumer, step)
                else:
                    return False
    return True


def make_plan(initial, goal, library):
    library["Start"] = [[], initial, []]
    library["Finish"] = [goal, [], []]
    steps = ["Start", "Finish"]
    orders = [["Start", "Finish"]]
    links = []
    open_list = []
    for cond in goal:
        open_list.append([cond, "Finish"])
    while len(open_list) > 0:
        item = open_list.pop(0)
        cond = item[0]
        need = item[1]
        producer = find_old_step(cond, need, steps, orders, library)
        if producer is None:
            producer = find_new_action(cond, steps, library)
            if producer is None:
                print("No action can achieve", cond)
                return None
            steps.append(producer)
            add_order(orders, "Start", producer)
            add_order(orders, producer, "Finish")
            for pre in library[producer][0]:
                open_list.append([pre, producer])
        add_order(orders, producer, need)
        links.append([producer, cond, need])
        if not fix_threats(steps, orders, links, library):
            print("A threat could not be resolved")
            return None
    return [steps, orders, links]


def linearize(steps, orders):
    result = []
    remaining = steps[:]
    while len(remaining) > 0:
        for step in remaining:
            blocked = False
            for order in orders:
                if order[1] == step and order[0] in remaining:
                    blocked = True
            if not blocked:
                result.append(step)
                remaining.remove(step)
                break
    return result


initial = input("Initial state: ").split()
goal = input("Goal: ").split()
count = int(input("Number of actions: "))
library = {}
for i in range(count):
    name = input("Action " + str(i + 1) + " name: ")
    preconditions = input("  Preconditions: ").split()
    effects = split_effects(input("  Effects: ").split())
    library[name] = [preconditions, effects[0], effects[1]]

plan = make_plan(initial, goal, library)
if plan is not None:
    print()
    print("Steps in the plan:")
    for step in plan[0]:
        print("  ", step)
    print("Ordering constraints (first must come before second):")
    for order in plan[1]:
        print("  ", order[0], "<", order[1])
    print("Causal links (producer --condition--> consumer):")
    for link in plan[2]:
        print("  ", link[0], "--" + link[1] + "-->", link[2])
    print("One possible full order:")
    print("  ", linearize(plan[0], plan[1]))
