from user import User
from account import Account
from currency import Currency

__transactions = []

class Transaction:

    def __init__(self, paid_by: User, paid_to: User|Account, amount: int, currency: str, timestamp: int):
        self.paid_by = paid_by
        self.paid_to = paid_to
        self.amount = amount
        self.currency = currency
        self.timestamp = timestamp
    
    def record_transaction(self, txn: "Transaction"):
        __transactions.append(txn)
    
    def get_user_transaction(self, user: User):
        user_txn = []
        for txn in __transactions:
            txn: Transaction
            if txn.paid_by.id == user.id:
                user_txn.append(txn)
            elif txn.paid_to.id == user.id:
                user_txn.append(txn)
        return user_txn
    
    