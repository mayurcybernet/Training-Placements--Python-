class Bank:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def deposite(self, amount):
        self.balance = balance + amount

    def get_balance(self):
        print("balance = ", self.balance)

account_no = 10000
balance = 2000
amount = 3000

b1 = Bank(account_no, balance)
b1.deposite(amount)
b1.get_balance()


