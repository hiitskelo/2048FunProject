
SIZE = 4

import random

class Game2048:
    def __init__(self):
        self.board = [[0] * SIZE for _ in range(SIZE)]
        self.score = 0
        self.add_tile()
        self.add_tile()

    def canmove(self, direction):
        direction = direction.lower()
        clone = self.clone()
        before = [row[:] for row in clone.board]

        if direction == "left":
            clone.move_left(spawn_tile=False)
        elif direction == "right":
            clone.move_right(spawn_tile=False)
        elif direction == "up":
            clone.move_up(spawn_tile=False)
        elif direction == "down":
            clone.move_down(spawn_tile=False)
        else:
            return False

        return before != clone.board



    def add_tile(self):
        empty_cells = [(i, j) for i in range(SIZE) for j in range(SIZE) if self.board[i][j] == 0]
        if not empty_cells:
            return
        i, j = random.choice(empty_cells)
        self.board[i][j] = 4 if random.random() < 0.1 else 2

    def print_board(self):
        for row in self.board:
            print("\t".join(str(num).rjust(4) if num else "   ." for num in row))
        print(f"Score: {self.score}\n")

    def compress(self, row):
        new_row = [num for num in row if num != 0]
        new_row += [0] * (SIZE - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return self.compress(row)

    def move_left(self, spawn_tile=True):
        moved = False
        for i in range(SIZE):
            original = self.board[i][:]
            self.board[i] = self.merge(self.compress(self.board[i]))
            if self.board[i] != original:
                moved = True
        if moved and spawn_tile:
            self.add_tile()

    def move_right(self, spawn_tile=True):
        original = self.board
        self.board = [row[::-1] for row in self.board]
        self.move_left(spawn_tile=False)  # don't spawn here
        self.board = [row[::-1] for row in self.board]
        if spawn_tile and self.board != original:
            self.add_tile()

    def move_up(self, spawn_tile=True):
        original = self.board
        self.board = list(map(list, zip(*self.board)))
        self.move_left(spawn_tile=False)
        self.board = list(map(list, zip(*self.board)))
        if spawn_tile and self.board != original:
            self.add_tile()

    def move_down(self, spawn_tile=True):
        original = self.board
        self.board = list(map(list, zip(*self.board)))
        self.move_right(spawn_tile=False)
        self.board = list(map(list, zip(*self.board)))
        if spawn_tile and self.board != original:
            self.add_tile()


    def print_board(self):
        def get_color(num):
            colors = {
                0: "\033[90m",   # Grey
                2: "\033[97m",   # White
                4: "\033[96m",   # Cyan
                8: "\033[92m",   # Green
                16: "\033[94m",  # Blue
                32: "\033[95m",  # Magenta
                64: "\033[91m",  # Red
                128: "\033[93m", # Yellow
                256: "\033[33m", # Dark yellow
                512: "\033[35m", # Purple
                1024: "\033[31m",# Bright Red
                2048: "\033[1;32m", # Bright Green
            }
            return colors.get(num, "\033[0m")  # default reset
        print("\033[0m" + "-" * 25)
        for row in self.board:
            print(" | ".join(
                f"{get_color(num)}{str(num).rjust(4) if num else '   .'}\033[0m"
                for num in row
            ))
        print(f"Score: {self.score}\n")

    def clone(self):
        clone = Game2048()
        clone.board = [row[:] for row in self.board]
        clone.score = self.score
        return clone