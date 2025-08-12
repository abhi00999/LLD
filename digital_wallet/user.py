

class User:
    __wallet_balance = 0

    def __init__(self, id: str, name: str, email: str):
        self.id = id
        self.name = name
        self.email = email
        self.__wallet_balance = 0
    
    def get_wallet_balance(self):
        return self.__wallet_balance
    
    def update_wallet_balance(self, amount: int):
        self.__wallet_balance += amount

