# Experiment 24: Implement Alpha-Beta Pruning to improve Minimax efficiency
def alphabeta(tree, maximizing, alpha=float("-inf"),
              beta=float("inf")):
    if isinstance(tree, int):
        return tree
    if maximizing:
        value = float("-inf")
        for child in tree:
            value = max(value, alphabeta(child, False, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    else:
        value = float("inf")
        for child in tree:
            value = min(value, alphabeta(child, True, alpha, beta))
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value
game_tree = [[3, 5, 6], [9, 1, 2], [0, -1, 4]]
print("Optimal value:", alphabeta(game_tree, True))
Optimal value: 3
