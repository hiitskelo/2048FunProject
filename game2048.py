import random
from calendar import firstweekday
from distutils.command.build_scripts import first_line_re

SIZE = 4



class Game2048:
    def __init__(self):
        self.board = [[0] * SIZE for _ in range(SIZE)]
        self.score = 0
        self.add_tile()
        self.add_tile()

    def canmove(self, direction):
        toMoveCells:int = 0
        if "TOP" == direction:
            for i in range(SIZE -1):
                for j in range(SIZE):
                    if self.board[j][i+1] != 0:
                        toMoveCells+=1
        if "DOWN" == direction:
            for i in range(SIZE -1):
                for j in range(SIZE):
                    if self.board[j][i] != 0:
                        toMoveCells+=1
        if "LEFT" == direction:
            for i in range(SIZE -1):
                for j in range(SIZE):
                    if self.board[i+1][j] != 0:
                        toMoveCells+=1
        if "RIGHT" == direction:
            for i in range(SIZE -1):
                for j in range(SIZE):
                    if self.board[i][j] != 0:
                        toMoveCells+=1
        return toMoveCells > 0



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

    def move_left(self):
        moved = False
        if self.canmove("LEFT"):
            for i in range(SIZE):
                original = self.board[i][:]
                self.board[i] = self.merge(self.compress(self.board[i]))
                if self.board[i] != original:
                    moved = True
            if moved:
                self.add_tile()
        else:
            print("Invalid Move")

    def move_right(self):
        if self.canmove("RIGHT"):
            self.board = [row[::-1] for row in self.board]
            self.move_left()
            self.board = [row[::-1] for row in self.board]
        else:
            print("Invalid Move")

    def move_up(self):
        if self.canmove("TOP"):
            self.board = list(map(list, zip(*self.board)))
            self.move_left()
            self.board = list(map(list, zip(*self.board)))
        else:
            print("Invalid Move")

    def move_down(self):
        if self.canmove("DOWN"):
            self.board = list(map(list, zip(*self.board)))
            self.move_right()
            self.board = list(map(list, zip(*self.board)))
        else:
            print("Invalid Move")
