import math

# Initialize board
board = [" " for _ in range(9)]

def print_board():
    print("---------")
    for i in range(3):
        row = []
        for j in range(3):
            index = i * 3 + j
            cell = str(index + 1) if board[index] == " " else board[index]
            row.append(cell)
        print("| " + " | ".join(row) + " |")
        print("---------")

def is_winner(b, player):
    win_conditions = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # columns
        (0,4,8),(2,4,6)            # diagonals
    ]
    return any(b[a]==b[b_]==b[c]==player for a,b_,c in win_conditions)

def available_moves(b):
    return [i for i, spot in enumerate(b) if spot == " "]

def minimax(b, depth, is_maximizing):
    if is_winner(b, "O"):
        return 1
    elif is_winner(b, "X"):
        return -1
    elif " " not in b:
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in available_moves(b):
            b[move] = "O"
            score = minimax(b, depth+1, False)
            b[move] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in available_moves(b):
            b[move] = "X"
            score = minimax(b, depth+1, True)
            b[move] = " "
            best_score = min(score, best_score)
        return best_score

def best_move():
    best_score = -math.inf
    move = None
    for i in available_moves(board):
        board[i] = "O"
        score = minimax(board, 0, False)
        board[i] = " "
        if score > best_score:
            best_score = score
            move = i
    return move

def main():
    print("لعبة Tic Tac Toe - أنت تلعب بـ X، والكمبيوتر بـ O")
    print_board()

    while True:
        if not available_moves(board):
            print("تعادل!")
            break

        # Player move
        try:
            move = int(input("أدخل رقم الخانة (1-9): "))
        except ValueError:
            print("الرجاء إدخال رقم صحيح.")
            continue

        index = move - 1
        if index not in available_moves(board):
            print("حركة غير صحيحة، حاول مرة أخرى.")
            continue

        board[index] = "X"
        print_board()
        if is_winner(board, "X"):
            print("مبروك، لقد فزت!")
            break
        if not available_moves(board):
            print("تعادل!")
            break

        # AI move
        ai_move = best_move()
        board[ai_move] = "O"
        print("حركة الذكاء الاصطناعي:")
        print_board()
        if is_winner(board, "O"):
            print("الذكاء الاصطناعي فاز!")
            break
        if not available_moves(board):
            print("تعادل!")
            break

if __name__ == "__main__":
    main()
