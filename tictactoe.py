"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    return X if x_count == o_count else O


def actions(board):
    if terminal(board):
        return set()
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] is EMPTY}


def result(board, action):
    if action is None:
        raise Exception("Invalid action: None")
    i, j = action
    if i not in range(3) or j not in range(3) or board[i][j] is not EMPTY:
        raise Exception(f"Invalid action: {action}")

    # copy board (row copies are enough since cells are scalars)
    new_board = [row[:] for row in board]
    new_board[i][j] = player(board)
    return new_board

def winner(board):
    lines = []


    for k in range(3):
        lines.append(board[k])  # row k
        lines.append([board[0][k], board[1][k], board[2][k]])  # col k


    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] is not None and line.count(line[0]) == 3:
            return line[0]
    return None


def terminal(board):
    if winner(board) is not None:
        return True
    return all(cell is not EMPTY for row in board for cell in row)

def utility(board):
    w = winner(board)
    if w == X:
        return 1
    if w == O:
        return -1
    return 0

def minimax(board):
    if terminal(board):
        return None

    current = player(board)

    def max_value(b, alpha, beta):
        if terminal(b):
            return utility(b), None
        v = -math.inf
        best = None
        for a in actions(b):
            val, _ = min_value(result(b, a), alpha, beta)
            if val > v:
                v, best = val, a
                alpha = max(alpha, v)
            if v >= beta:
                break
        return v, best

    def min_value(b, alpha, beta):
        if terminal(b):
            return utility(b), None
        v = math.inf
        best = None
        for a in actions(b):
            val, _ = max_value(result(b, a), alpha, beta)
            if val < v:
                v, best = val, a
                beta = min(beta, v)
            if v <= alpha:
                break
        return v, best

    if current == X:
        _, move = max_value(board, -math.inf, math.inf)
    else:
        _, move = min_value(board, -math.inf, math.inf)
    return move
