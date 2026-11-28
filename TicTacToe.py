def display_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def check_win(board, player):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for combo in wins:
        if board[combo[0]] == player and board[combo[1]] == player and board[combo[2]] == player:
            return True
    return False


def check_draw(board):
    for spot in board:
        if spot != "X" and spot != "O":
            return False
    return True


def get_move(board, player):
    while True:
        move = input(f"Player {player}, pick a spot (1-9): ")
        if move not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("Invalid! Pick number 1 to 9.")
            continue
        spot = int(move) - 1
        if board[spot] == "X" or board[spot] == "O":
            print("Spot taken! Pick another one.")
            continue
        return spot


def play_game():
    board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    current = "X"

    while True:
        display_board(board)
        spot = get_move(board, current)
        board[spot] = current

        if check_win(board, current):
            display_board(board)
            print(f"Player {current} wins!")
            break

        if check_draw(board):
            display_board(board)
            print("It's a draw!")
            break

        if current == "X":
            current = "O"
        else:
            current = "X"


play_game()