from game2048 import Game2048
from sim import Net

import time
import math
import torch

SIZE = 4

def main():
    game = Game2048()

    turn = 0
    while any(game.canmove(dir) for dir in ["left", "right", "up", "down"]):
        move = get_best_move(game, depth=3)
        if move:
            print(f"AI chooses: {move}")
            getattr(game, f"move_{move}")()
        else:
            break
        game.print_board()


def get_available_moves(game):
    moves = []
    for move, func in zip("wasd", [game.move_up, game.move_left, game.move_down, game.move_right]):
        # Clone the board to test the move without affecting the real game
        clone = Game2048()
        clone.board = [row[:] for row in game.board]
        clone.score = game.score
        func_clone = getattr(clone, f"move_{move_dict[move]}")
        func_clone()
        if clone.board != game.board:
            moves.append(move)
    return moves

move_dict = {'w': 'up', 'a': 'left', 's': 'down', 'd': 'right'}

model = Net()
model.load_state_dict(torch.load("model2048.pth"))
model.eval()

import math

def log_board(board):
    return [math.log2(v) if v > 0 else 0 for row in board for v in row]

def evaluate(board):
    with torch.no_grad():
        flat = torch.tensor(log_board(board), dtype=torch.float32)
        prediction = model(flat).item()

        # Heuristics
        smoothness = calculate_smoothness(board)
        monotonicity = calculate_monotonicity(board)
        empty_tiles = sum(1 for row in board for v in row if v == 0)
        max_tile = max(max(row) for row in board)
        corner_bonus = is_max_tile_in_corner(board, max_tile)

        # Blend model prediction and heuristics
        score = (
                prediction * 0.4 +
                smoothness * 0.1 +
                monotonicity * 0.2 +
                empty_tiles * 2 +
                corner_bonus * 10
        )
        return score



def get_best_move(game, depth):
    best_move = None
    best_score = float('-inf')
    for move in ["left", "right", "up", "down"]:
        if game.canmove(move):
            clone = game.clone()
            getattr(clone, f"move_{move}")(spawn_tile=False)
            score = expectiMax(clone, depth - 1, False)
            if score > best_score:
                best_score = score
                best_move = move
    return best_move


def expectiMax(game, depth, is_player_turn):
    if depth == 0 or not any(game.canmove(dir) for dir in ["left", "right", "up", "down"]):
        return evaluate(game.board)

    if is_player_turn:
        # Maximize: try all moves
        best = float('-inf')
        for move in ["left", "right", "up", "down"]:
            if game.canmove(move):
                clone = game.clone()
                getattr(clone, f"move_{move}")(spawn_tile=False)
                score = expectiMax(clone, depth - 1, False)
                best = max(best, score)
        return best
    else:
        # Expectation: average over all possible tile spawns
        empty = [(i, j) for i in range(SIZE) for j in range(SIZE) if game.board[i][j] == 0]
        if not empty:
            return evaluate(game.board)

        total = 0
        for (i, j) in empty:
            for value, prob in [(2, 0.9), (4, 0.1)]:
                clone = game.clone()
                clone.board[i][j] = value
                total += prob * expectiMax(clone, depth - 1, True)
        return total / len(empty)

def calculate_smoothness(board):
    smoothness = 0
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] != 0:
                value = math.log(board[i][j], 2)
                for dx, dy in [(1, 0), (0, 1)]:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < SIZE and 0 <= nj < SIZE and board[ni][nj] != 0:
                        neighbor_value = math.log(board[ni][nj], 2)
                        smoothness -= abs(value - neighbor_value)
    return smoothness

def calculate_monotonicity(board):
    totals = [0, 0, 0, 0]

    # Rows
    for row in board:
        for i in range(1, SIZE):
            if row[i - 1] and row[i]:
                if row[i - 1] > row[i]:
                    totals[0] += math.log(row[i - 1], 2) - math.log(row[i], 2)
                else:
                    totals[1] += math.log(row[i], 2) - math.log(row[i - 1], 2)

    # Columns
    for j in range(SIZE):
        for i in range(1, SIZE):
            if board[i - 1][j] and board[i][j]:
                if board[i - 1][j] > board[i][j]:
                    totals[2] += math.log(board[i - 1][j], 2) - math.log(board[i][j], 2)
                else:
                    totals[3] += math.log(board[i][j], 2) - math.log(board[i - 1][j], 2)

    return -min(totals[0], totals[1]) - min(totals[2], totals[3])

def is_max_tile_in_corner(board, max_tile):
    corners = [(0, 0), (0, SIZE - 1), (SIZE - 1, 0), (SIZE - 1, SIZE - 1)]
    return 2 if any(board[i][j] == max_tile for i, j in corners) else 0.5


if __name__ == "__main__":
    main()
