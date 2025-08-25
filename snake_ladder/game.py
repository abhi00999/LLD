from player import Player
from typing import List
from board import Board
from dice import Dice
from piece import Piece

# Singleton Game class
class Game:
    __instance = None

    @staticmethod
    def get_instance():
        if not Game.__instance:
            Game.__instance = Game()
        return Game.__instance

    def __init__(self):
        if Game.__instance is not None:
            raise Exception("This class is a Singleton!")
        self.players: List[Player] = []
        self.board: Board = None
        self.dice: Dice = Dice()

    def set_board(self, board: Board):
        self.board = board

    def add_player(self, name: str, colour: str):
        player = Player(name, Piece(colour))
        self.players.append(player)
        return player
    
    def start(self):
        if not self.board:
            raise ValueError("Board is not set!")
        game_over = False
        while not game_over:
            for player in self.players:
                roll = self.dice.roll()
                print(f"{player.name} rolled a {roll}")
                new_pos = player.piece.move_piece(roll, self.board)
                print(f"{player.name} moved to {new_pos}")
                if player.piece.has_won(self.board):
                    print(f"🎉 {player.name} has won the game! 🎉")
                    game_over = True
                    break