from game import Game
from board import Board

# Game Demo
class GameDemo:
    @staticmethod
    def main():
        game = Game.get_instance()
        board = Board(100)
        board.add_snake(99, 54)
        board.add_snake(70, 55)
        board.add_snake(52, 42)
        board.add_ladder(6, 25)
        board.add_ladder(11, 40)
        board.add_ladder(60, 85)

        game.set_board(board)
        game.add_player("Player 1", "Red")
        game.add_player("Player 2", "Blue")
        game.add_player("Player 3", "Green")
        game.start()

if __name__ == "__main__":
    GameDemo.main()