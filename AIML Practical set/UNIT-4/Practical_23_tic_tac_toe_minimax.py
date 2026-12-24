# Experiment 23: Implement a 3x3 Tic-Tac-Toe game-playing agent using Minimax
WIN = [(0,1,2),(3,4,5),(6,7,8),
       (0,3,6),(1,4,7),(2,5,8),
       (0,4,8),(2,4,6)]
def winner(b):
    for a,c,d in WIN:
        if b[a] == b[c] == b[d] and b[a] != " ":
            return b[a]
    return None
def minimax(b, is_max):
    w = winner(b)
    if w == "X": return 1
    if w == "O": return -1
    if " " not in b: return 0
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "X" if is_max else "O"
            scores.append(minimax(b, not is_max))
            b[i] = " "
    return max(scores) if is_max else min(scores)
board = ["X","O","X"," ","O"," "," "," "," "]
best_move, best_score = None, -2
for i in range(9):
    if board[i] == " ":
        board[i] = "X"
        score = minimax(board, False)
        board[i] = " "
        if score > best_score:
            best_move, best_score = i, score
print("Best move index:", best_move)
Best move index: 6
