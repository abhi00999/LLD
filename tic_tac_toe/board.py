from typing import List

from player import Player

class Board:
    __board: List[List[str]]
    __symbols: List[str]

    def __init__(self):
        self.__board = self.__initialize_board()
        self.__symbols = ['X','O']

    def __initialize_board(self):
        board = []
        for _ in range(0,3):
            row = []
            for _ in range(0,3):
                row.append('_')
            board.append(row)
        return board    
    
    def get_board(self):
        return self.__board
    
    def __check_for_winner(self, player: Player):
        current_symbol = self.__symbols[player.id]
        win_cnt = [0,0,0,0]
        for i in range(0,3):
            for j in range(0,3):
                if self.__board[i][j] == current_symbol:
                    if i==j:
                        win_cnt[0] += 1
                    elif i+j == 2:
                        win_cnt[1] += 1
                    win_cnt[2] += 1
                if self.__board[j][i] == current_symbol:
                    win_cnt[3] += 1
            if 3 in win_cnt:
                return True
        return False        
    
    def move(self, row: int, col: int, player: Player):
        self.__board[row][col] = self.__symbols[player.id]
        var = self.__check_for_winner(player)

    

