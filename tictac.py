# 16. Tic-Tac-Toe AI (Minimax)
# You are X and the computer is O. Squares are numbered 1 to 9:
#   1 2 3
#   4 5 6
#   7 8 9

LINES = [[0, 1, 2], [3, 4, 5], [6, 7, 8],
         [0, 3, 6], [1, 4, 7], [2, 5, 8],
         [0, 4, 8], [2, 4, 6]]


def print_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_winner(board):
    for line in LINES:
        a = board[line[0]]
        b = board[line[1]]
        c = board[line[2]]
        if a != " " and a == b and b == c:
            return a
    return None


def is_full(board):
    return " " not in board


def minimax(board, ai_turn):
    winner = check_winner(board)
    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if is_full(board):
        return 0
    if ai_turn:
        best = -2
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                value = minimax(board, False)
                board[i] = " "
                if value > best:
                    best = value
    else:
        best = 2
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                value = minimax(board, True)
                board[i] = " "
                if value < best:
                    best = value
    return best


def best_move(board):
    if board == [" "] * 9:
        return 4
    best_value = -2
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            value = minimax(board, False)
            board[i] = " "
            if value > best_value:
                best_value = value
                move = i
    return move


board = [" "] * 9
first = input("Do you want to play first? (y/n): ")
human_turn = first == "y"
print_board(board)
while check_winner(board) is None and not is_full(board):
    if human_turn:
        text = input("Your move (1-9): ")
        while (
            not text.isdigit()
            or int(text) < 1
            or int(text) > 9
            or board[int(text) - 1] != " "
        ):
            text = input("Not allowed. Choose an empty square (1-9): ")
        board[int(text) - 1] = "X"
    else:
        move = best_move(board)
        board[move] = "O"
        print("Computer plays", move + 1)
    print_board(board)
    human_turn = not human_turn
winner = check_winner(board)
if winner == "X":
    print("You win!")
elif winner == "O":
    print("Computer wins!")
else:
    print("It is a draw")
