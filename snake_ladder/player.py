from piece import Piece

# Player has a name and a piece
class Player:
    def __init__(self, name: str, piece: Piece):
        self.name = name
        self.piece = piece