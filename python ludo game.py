import random

# Simple CLI Ludo (2 players)
# Fixed version (removed emojis + safer input handling)

BOARD_SIZE = 30

class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol
        self.position = -1  # -1 means not started

    def move(self, steps):
        if self.position == -1:
            if steps == 6:
                self.position = 0
        else:
            self.position += steps
            if self.position > BOARD_SIZE:
                self.position = BOARD_SIZE

    def has_won(self):
        return self.position == BOARD_SIZE


def roll_dice():
    return random.randint(1, 6)


def print_board(players):
    board = ['.'] * (BOARD_SIZE + 1)

    for p in players:
        if p.position >= 0:
            board[p.position] = p.symbol

    print("\nBoard:")
    print(' '.join(board))
    print()


def play_game():
    print("Welcome to Simple Ludo Game")

    p1 = Player("Player 1", 'A')
    p2 = Player("Player 2", 'B')

    players = [p1, p2]
    turn = 0

    while True:
        current = players[turn % 2]

        try:
            input(current.name + " press Enter to roll dice...")
        except:
            pass  # handles environments where input may fail

        dice = roll_dice()
        print(current.name + " rolled:", dice)

        current.move(dice)
        print(current.name + " position:", current.position)

        print_board(players)

        if current.has_won():
            print(current.name + " wins the game!")
            break

        if dice != 6:
            turn += 1


if __name__ == "__main__":
    play_game()
