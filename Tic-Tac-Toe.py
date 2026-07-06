import math

# Simple function to print the game board
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

# Check if there is a winner or if it's a draw
def check_winner(b):
    # Checking rows and columns
    for i in range(3):
        if b[i][0] == b[i][1] == b[i][2] and b[i][0] != ' ':
            return b[i][0]
        if b[0][i] == b[1][i] == b[2][i] and b[0][i] != ' ':
            return b[0][i]
            
    # Checking diagonals
    if b[0][0] == b[1][1] == b[2][2] and b[0][0] != ' ':
        return b[0][0]
    if b[0][2] == b[1][1] == b[2][0] and b[0][2] != ' ':
        return b[0][2]
        
    # Check for empty cells
    for row in b:
        if ' ' in row:
            return None
            
    return 'Draw'

# Core Minimax algorithm logic
def minimax(board, depth, is_maximizing):
    res = check_winner(board)
    if res == 'O': return 1
    if res == 'X': return -1
    if res == 'Draw': return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[i][j] = ' '
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[i][j] = ' '
                    best_score = min(score, best_score)
        return best_score

# Find the best possible move for the AI
def find_best_move(board):
    best_score = -math.inf
    move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                score = minimax(board, 0, False)
                board[i][j] = ' '
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move

def main():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    print("--- Welcome to Tic-Tac-Toe AI ---")
    print("You are 'X' and AI is 'O'\n")
    print_board(board)

    while True:
        # Human player turn
        try:
            row, col = map(int, input("Enter row and col (0-2) separated by space: ").split())
            if board[row][col] != ' ':
                print("Cell already occupied! Try again.")
                continue
        except (ValueError, IndexError):
            print("Invalid input! Enter numbers between 0 and 2.")
            continue

        board[row][col] = 'X'
        
        if check_winner(board): 
            break

        # AI player turn
        print("\nAI is thinking...")
        ai_row, ai_col = find_best_move(board)
        if ai_row != -1:
            board[ai_row][ai_col] = 'O'
            
        print_board(board)
        if check_winner(board): 
            break

    print_board(board)
    end_res = check_winner(board)
    if end_res == 'Draw':
        print("It's a tie!")
    else:
        print(f"Winner is: {end_res}")

if __name__ == "__main__":
    main()