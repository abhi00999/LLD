import random

class User:
    def __init__(self, name: str, email: str):
        self.__id = random.randint(0,2000)
        self.name = name
        self.email = email
    
    def get_id(self):
        return self.__id