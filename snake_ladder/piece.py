from board import Board

# Piece class is responsible for moving and handling snakes/ladders
class Piece:
    def __init__(self, colour: str):
        self.colour = colour
        self.position = 1

    def move_piece(self, roll: int, board: Board):
        size = len(board.get_board())
        new_pos = self.position + roll

        # If roll goes beyond board, stay in place
        if new_pos > size:
            return self.position

        # Check for snakes
        for snake in board.get_snakes():
            if new_pos == snake[0]:
                print(f"Oops! Bitten by snake: {snake[0]} -> {snake[1]}")
                new_pos = snake[1]

        # Check for ladders
        for ladder in board.get_ladders():
            if new_pos == ladder[0]:
                print(f"Yay! Climbed ladder: {ladder[0]} -> {ladder[1]}")
                new_pos = ladder[1]

        self.position = new_pos
        return self.position

    def has_won(self, board: Board):
        return self.position == len(board.get_board())