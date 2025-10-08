class BankAccount:
    bank_name = "BSI"

    def __init__(self, owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance :
            self.balance -= amount
        else :
            print("Not Enough funds !")

    def show_balance(self):
        print(self.owner,"Balance", self.balance)


a1 = BankAccount("Marco", 150)
a2 = BankAccount("Agus", 50)

a1.deposit(20)
a1.withdraw(50)
a1.show_balance()

a2.deposit(100)
a2.withdraw(70)
a2.show_balance()


