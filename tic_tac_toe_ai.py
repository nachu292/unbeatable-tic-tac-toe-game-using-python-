#!/usr/bin/env python3
"""Unbeatable Tic-Tac-Toe playable in terminal using minimax.

Run interactive game:
  python tic_tac_toe_ai.py

Run automated self-tests (non-interactive):
  python tic_tac_toe_ai.py --test
"""
import sys


def print_board(b):
    rows = [b[0:3], b[3:6], b[6:9]]
    lines = []
    for r in rows:
        lines.append(' | '.join([c if c != ' ' else '_' for c in r]))
    print('\n'.join(lines))


def available_moves(board):
    return [i for i, v in enumerate(board) if v == ' ']


def winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    if ' ' not in board:
        return 'Draw'
    return None


def minimax(board, depth, is_maximizing, ai_sym, human_sym):
    win = winner(board)
    if win == ai_sym:
        return 10 - depth, None
    elif win == human_sym:
        return depth - 10, None
    elif win == 'Draw':
        return 0, None

    if is_maximizing:
        best_score = -999
        best_move = None
        for m in available_moves(board):
            board[m] = ai_sym
            score, _ = minimax(board, depth + 1, False, ai_sym, human_sym)
            board[m] = ' '
            if score > best_score:
                best_score = score
                best_move = m
        return best_score, best_move
    else:
        best_score = 999
        best_move = None
        for m in available_moves(board):
            board[m] = human_sym
            score, _ = minimax(board, depth + 1, True, ai_sym, human_sym)
            board[m] = ' '
            if score < best_score:
                best_score = score
                best_move = m
        return best_score, best_move


def get_best_move(board, ai_sym, human_sym):
    _, move = minimax(board, 0, True, ai_sym, human_sym)
    return move


def human_turn(board, human_sym):
    while True:
        try:
            s = input('Enter your move (1-9): ').strip()
            if s.lower() in ('q', 'quit', 'exit'):
                print('Goodbye')
                sys.exit(0)
            pos = int(s) - 1
            if pos < 0 or pos > 8:
                print('Invalid position. Choose 1-9.')
                continue
            if board[pos] != ' ':
                print('Cell already taken. Choose another.')
                continue
            board[pos] = human_sym
            break
        except ValueError:
            print('Please enter a number 1-9.')


def play_interactive():
    print('Welcome to Tic-Tac-Toe with unbeatable AI!')
    board = [' '] * 9
    while True:
        sym = input(
            'Choose your symbol (X goes first) - X or O [X]: ').strip().upper()
        if sym == '':
            sym = 'X'
        if sym in ('X', 'O'):
            human_sym = sym
            ai_sym = 'O' if human_sym == 'X' else 'X'
            break
        else:
            print('Please choose X or O.')

    current = 'X'  # X always goes first
    while True:
        print('\nCurrent board:')
        print_board(board)
        w = winner(board)
        if w:
            if w == 'Draw':
                print('Game ended in a draw.')
            else:
                print(f'{w} wins!')
            break

        if current == human_sym:
            human_turn(board, human_sym)
        else:
            print("AI is thinking...")
            mv = get_best_move(board, ai_sym, human_sym)
            if mv is None:
                # fallback (shouldn't happen)
                mv = available_moves(board)[0]
            board[mv] = ai_sym

        current = 'O' if current == 'X' else 'X'


def run_self_test():
    def test_block():
        # Human (X) is about to win at position 2, AI (O) must block at 2.
        board = ['X', 'X', ' ', ' ', 'O', ' ', ' ', ' ', ' ']
        ai = 'O'
        human = 'X'
        move = get_best_move(board[:], ai, human)
        assert move == 2, f'Block test failed, got {move}'

    def test_win():
        # AI (O) can win by placing at 2.
        board = ['O', 'O', ' ', 'X', 'X', ' ', ' ', ' ', ' ']
        ai = 'O'
        human = 'X'
        move = get_best_move(board[:], ai, human)
        assert move == 2, f'Win test failed, got {move}'

    print('Running self-tests...')
    test_block()
    test_win()
    print('All tests passed.')


if __name__ == '__main__':
    if '--test' in sys.argv:
        run_self_test()
    else:
        play_interactive()
