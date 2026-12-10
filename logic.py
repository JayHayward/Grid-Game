# logic.py

def reset():
    board = ['~']*9
    winner = None
    player = 'p1'
    return board, winner, player


def set_win_cons():
    win_conditions = [
        (0,1,2),
        (3,4,5),
        (6,7,8),
        (0,3,6),
        (1,4,7),
        (2,5,8),
        (0,4,8),
        (2,4,6),
    ]
    return win_conditions


def check_winner(board, win_conditions):  # pure rules logic
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] and board[a] != '~':
            return board[a]  # returns the winning mark, or None if no winner
    return None


def next_player(player):  # turn progression / player swapping
    return 'p2' if player == 'p1' else 'p1'
