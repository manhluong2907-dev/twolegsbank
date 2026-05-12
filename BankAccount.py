class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance< amount :
            return "Not enough money"
        else:
            self.balance -= amount

    def show_balance(self):
        print (self.name ,self.balance)

acc = BankAccount("Manh",1000)

acc.deposit(500)
acc.withdraw(300)
acc.show_balance()

    
