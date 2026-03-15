import math
b= [" " for _ in range(9)]
def print_board():
    for i in range(0, 9, 3):
        print(b[i] + " | " + b[i+1] + " | " + b[i+2])
        if i < 6:
            print("--+---+--")
def check_winner(player):
    w_p= [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for pos in w_p:
        if b[pos[0]] == b[pos[1]] == b[pos[2]] == player:
            return True
    return False
def is_full():
    return " " not in b
def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if is_full():
        return 0
    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score
def ai_move():
    best_score = -math.inf
    move = 0
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(False)
            b[i] = " "
            if score > best_score:
                best_score = score
                move = i
    b[move] = "O"
def human_move():
    move = int(input("Enter position (1-9): ")) - 1
    if b[move] == " ":
        b[move] = "X"
    else:
        print("Invalid move")
        human_move()
def game():
    print("Positions:")
    print("1 | 2 | 3")
    print("4 | 5 | 6")
    print("7 | 8 | 9\n")
    while True:
        print_board()
        human_move()
        if check_winner("X"):
            print_board()
            print("You Win!")
            break
        if is_full():
            print("Draw!")
            break 
        ai_move() 
        if check_winner("O"):
            print_board()
            print("AI Wins!")
            break    
        if is_full():
            print("Draw!")
            break
game()