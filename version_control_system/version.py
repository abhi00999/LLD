import random

class Version:
    __id: int = random.randint(0,2000)

    def __init__(self, number: int):
        ...

    def get_id(self):
        return self.__id