"""
Tic Tac Toe Player
"""

import math
import copy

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
    """
    Returns player who has the next turn on a board.
    X goes first. If the board is terminal, any value is acceptable.
    """
    # Count X and O
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)

    # X moves first and players alternate
    if x_count <= o_count:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    Any return value is acceptable if board is terminal.
    """
    if terminal(board):
        return set()

    moves = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                moves.add((i, j))
    return moves


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    Does NOT mutate the input board.
    Raises an Exception if action is invalid.
    """
    if action not in actions(board):
        raise Exception("Invalid action")

    i, j = action
    new_board = [row.copy() for row in board]  # shallow copy of rows is enough
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one. Otherwise returns None.
    Checks rows, columns, and diagonals.
    """
    # Check rows
    for i in range(3):
        if board[i][0] is not None and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]

    # Check columns
    for j in range(3):
        if board[0][j] is not None and board[0][j] == board[1][j] == board[2][j]:
            return board[0][j]

    # Check diagonals
    if board[0][0] is not None and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] is not None and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    return None


def terminal(board):
    """
    Returns True if game is over (someone has won or no empty cells), False otherwise.
    """
    if winner(board) is not None:
        return True

    # If any empty cell exists, not terminal
    for row in board:
        if EMPTY in row:
            return False

    # No winner and no empty cells -> tie
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    Assumes board is terminal.
    """
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    If board is terminal, returns None.
    """

    if terminal(board):
        return None

    current_player = player(board)

    # Define recursive helper functions
    def max_value(b):
        if terminal(b):
            return utility(b), None
        v = -math.inf
        best_move = None
        for action in actions(b):
            new_b = result(b, action)
            min_v, _ = min_value(new_b)
            if min_v > v:
                v = min_v
                best_move = action
                # short-circuit for immediate win
                if v == 1:
                    break
        return v, best_move

    def min_value(b):
        if terminal(b):
            return utility(b), None
        v = math.inf
        best_move = None
        for action in actions(b):
            new_b = result(b, action)
            max_v, _ = max_value(new_b)
            if max_v < v:
                v = max_v
                best_move = action
                # short-circuit for immediate loss for maximizer (i.e., best for minimizer)
                if v == -1:
                    break
        return v, best_move

    if current_player == X:
        _, move = max_value(board)
        return move
    else:
        _, move = min_value(board)
        return move
