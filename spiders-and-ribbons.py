def display_board(board):
    print("\n")
    print(f" {board[1]} | {board[2]} | {board[3]}")
    print("---+---+---")
    print(f" {board[4]} | {board[5]} | {board[6]}")
    print("---+---+---")
    print(f" {board[7]} | {board[8]} | {board[9]}")
    print("\n")

def check_winner(board, player):
    win_combinations = [
        (1, 2, 3), (4, 5, 6), (7, 8, 9),     # rows
        (1, 4, 7), (2, 5, 8), (3, 6, 9),     # columns
        (1, 5, 9), (3, 5, 7)                 # diagonals
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in win_combinations)

def board_full(board):
    return all(space != " " for space in board.values())

def spiders_ribbons():
    board = {i: " " for i in range(1, 10)}
    current_player = "𐙚"

    while True:
        display_board(board)
        print(f"Player {current_player}'s turn.")

        try:
            move = int(input("Choose a position (1–9): "))
            if move not in board or board[move] != " ":
                print("Invalid move. Try again.")
                continue
        except ValueError:
            print("Please enter a number.")
            continue

        board[move] = current_player

        # Check winner
        if check_winner(board, current_player):
            display_board(board)
            print(f"Player {current_player} WINS!")
            break

        # Check draw
        if board_full(board):
            display_board(board)
            print("It's a DRAW!")
            break

        # Switch player
        current_player = "🕷" if current_player == "𐙚" else "𐙚"

    print("Game Over!")

if __name__ == "__main__":
    spiders_ribbons()



