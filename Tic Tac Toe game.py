# Creating the board
board = [" " for i in range(9)]

# Function to display the board
def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

# Function to check for a winner
def check_winner(player):
    winning_combinations = [
        [0, 1, 2],  # Rows
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],  # Columns
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],  # Diagonals
        [2, 4, 6]
    ]

    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False

# Function to check if the board is full
def board_full():
    return " " not in board

# Main game loop
current_player = "X"

while True:
    print_board()

    try:
        move = int(input(f"Player {current_player}, enter a position (1-9): ")) - 1

        if move < 0 or move > 8:
            print("Please enter a number between 1 and 9.")
            continue

        if board[move] != " ":
            print("That position is already taken.")
            continue

        board[move] = current_player

        if check_winner(current_player):
            print_board()
            print(f"🎉 Player {current_player} wins!")
            break

        if board_full():
            print_board()
            print("It's a draw!")
            break

        # Switch player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    except ValueError:
        print("Please enter a valid number.")