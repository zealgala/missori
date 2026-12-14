# 14. Game Playing: the game of Nim (last stick wins)
# There is a pile of sticks. Players take turns removing 1, 2 or 3 sticks.
# The player who takes the last stick wins. The computer plays perfectly.


def make_win_table(total):
    # win[n] is True if the player to move with n sticks can force a win
    win = [False]
    for n in range(1, total + 1):
        result = False
        for take in [1, 2, 3]:
            if take <= n and not win[n - take]:
                result = True
        win.append(result)
    return win


def computer_move(sticks, win):
    for take in [1, 2, 3]:
        if take <= sticks and not win[sticks - take]:
            return take
    return 1


sticks = int(input("Number of sticks in the pile: "))
turn = int(input("Who plays first? (1 = you, 2 = computer): "))
win = make_win_table(sticks)
while sticks > 0:
    print()
    print("Sticks left:", sticks)
    if turn == 1:
        text = input("Your move (take 1, 2 or 3): ")
        while not text.isdigit() or not 1 <= int(text) <= 3 or int(text) > sticks:
            text = input("Not allowed. Take 1, 2 or 3: ")
        take = int(text)
        sticks = sticks - take
        if sticks == 0:
            print("You took the last stick. YOU WIN!")
        turn = 2
    else:
        take = computer_move(sticks, win)
        print("Computer takes", take)
        sticks = sticks - take
        if sticks == 0:
            print("Computer took the last stick. COMPUTER WINS!")
        turn = 1
