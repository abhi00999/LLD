from user import User

class Account:

    def __init__(self, account_number: str, ifsc: str, account_holder: User):
        self.account_number = account_number
        self.ifsc = ifsc
        self.account_holder = account_holder
    
    def has_sufficient_balance(self, amount: int, currency: str):
        return True
    
    def initiate_fund_transfer(amount: str, currency: str):
        return True