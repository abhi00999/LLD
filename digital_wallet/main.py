from user import User
from account import Account
from currency import Currency

class WalletService:
    __instance = None
    __users = {}

    def __init__(self):
        if WalletService.__instance is not None:
            return {"This class is Singleton, FU"}
        self.__users = {}
        WalletService.__instance = self
    
    @staticmethod
    def get_instance(self):
        if not WalletService.__instance:
            return WalletService()
        return WalletService.__instance
    
    def add_user(self):
        ...
    
    def update_user(self):
        ...
    
    def fund_transfer(self, paid_by: User, paid_to: User|Account, amount: int):
        if paid_by.get_wallet_balance() >= amount:
            paid_by.update_wallet_balance(-amount)

            if isinstance(paid_to) == User:
                paid_to.update_wallet_balance(amount)
            elif isinstance(paid_to) == Account:
                paid_to.initiate_fund_transfer(amount)