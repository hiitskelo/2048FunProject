from game2048 import Game2048


def main():
    game = Game2048()
    game.print_board()

    while True:
        move = input("Enter move (w/a/s/d): ")
        if move == 'w':
            game.move_up()
        elif move == 'a':
            game.move_left()
        elif move == 's':
            game.move_down()
        elif move == 'd':
            game.move_right()
        else:
            print("Invalid move.")
            continue
        game.print_board()

if __name__ == "__main__":
    main()
