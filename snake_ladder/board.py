from typing import List
import random

# Board holds positions, snakes and ladders
class Board:
    def __init__(self, n: int):
        self.__board: List[int] = []
        self.__snake: List[List[int]] = []
        self.__ladder: List[List[int]] = []
        self.__initialize_board(n)

    def __initialize_board(self, n: int):
        self.__board = [i for i in range(1, n + 1)]

    def add_snake(self, start: int, end: int):
        if start <= end:
            raise ValueError("Snake must have head > tail")
        self.__snake.append([start, end])

    def add_ladder(self, start: int, end: int):
        if start >= end:
            raise ValueError("Ladder must have base < top")
        self.__ladder.append([start, end])

    def get_snakes(self):
        return self.__snake

    def get_ladders(self):
        return self.__ladder

    def get_board(self):
        return self.__board