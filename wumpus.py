# 8. Wumpus World (4 x 4 grid)
# Rows and columns are numbered 0 to 3. The agent starts at row 0, column 0.
# Keys: w = up, s = down, a = left, d = right, f = shoot the arrow, q = quit
# Sample input:
#   Wumpus position (row col): 2 0
#   Number of pits: 2
#   Pit 1 (row col): 1 2
#   Pit 2 (row col): 3 3
#   Gold position (row col): 2 1

SIZE = 4


def is_inside(position):
    return 0 <= position[0] < SIZE and 0 <= position[1] < SIZE


def get_neighbours(position):
    row = position[0]
    col = position[1]
    cells = [[row - 1, col], [row + 1, col], [row, col - 1], [row, col + 1]]
    result = []
    for cell in cells:
        if is_inside(cell):
            result.append(cell)
    return result


def is_near(position, targets):
    for cell in get_neighbours(position):
        if cell in targets:
            return True
    return False


def get_step(key):
    if key == "w":
        return [-1, 0]
    if key == "s":
        return [1, 0]
    if key == "a":
        return [0, -1]
    if key == "d":
        return [0, 1]
    return [0, 0]


def move_position(position, key):
    step = get_step(key)
    return [position[0] + step[0], position[1] + step[1]]


def arrow_hits(position, key, wumpus):
    cell = move_position(position, key)
    while is_inside(cell):
        if cell == wumpus:
            return True
        cell = move_position(cell, key)
    return False


def show_percepts(position, wumpus, wumpus_alive, pits, gold):
    print()
    print("You are at", position)
    felt = 0
    if wumpus_alive and is_near(position, [wumpus]):
        print("You smell a STENCH")
        felt = felt + 1
    if is_near(position, pits):
        print("You feel a BREEZE")
        felt = felt + 1
    if position == gold:
        print("You see GLITTER")
        felt = felt + 1
    if felt == 0:
        print("Nothing special here")


def play(wumpus, pits, gold):
    position = [0, 0]
    wumpus_alive = True
    arrows = 1
    score = 0
    while True:
        show_percepts(position, wumpus, wumpus_alive, pits, gold)
        key = input("Move (w/a/s/d), f = shoot, q = quit: ")
        if key == "q":
            print("Game ended. Score:", score)
            break
        elif key == "f":
            if arrows == 0:
                print("You have no arrows left")
            else:
                direction = input("Shoot in which direction (w/a/s/d): ")
                arrows = 0
                score = score - 10
                if wumpus_alive and arrow_hits(position, direction, wumpus):
                    wumpus_alive = False
                    print("You hear a SCREAM. The Wumpus is dead!")
                else:
                    print("The arrow missed")
        elif key in ["w", "a", "s", "d"]:
            new_position = move_position(position, key)
            if is_inside(new_position):
                position = new_position
                score = score - 1
            else:
                print("BUMP! There is a wall")
            if position in pits:
                score = score - 1000
                print("You fell into a pit. Game over! Score:", score)
                break
            if wumpus_alive and position == wumpus:
                score = score - 1000
                print("The Wumpus ate you. Game over! Score:", score)
                break
            if position == gold:
                score = score + 1000
                print("You found the GOLD. You win! Score:", score)
                break
        else:
            print("Invalid key")


wumpus_words = input("Wumpus position (row col): ").split()
wumpus = [int(wumpus_words[0]), int(wumpus_words[1])]
pit_count = int(input("Number of pits: "))
pits = []
for i in range(pit_count):
    pit_words = input("Pit " + str(i + 1) + " (row col): ").split()
    pits.append([int(pit_words[0]), int(pit_words[1])])
gold_words = input("Gold position (row col): ").split()
gold = [int(gold_words[0]), int(gold_words[1])]

if [0, 0] == wumpus or [0, 0] in pits or [0, 0] == gold:
    print("Nothing can be placed on the start square (0 0)")
else:
    play(wumpus, pits, gold)
