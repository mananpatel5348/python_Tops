class BankAccount:
    def __init__(self):
        self.accName = "Manan"
        self.accNo = 123456789

    def display(self):
        print(self.accName)
        print(self.accNo)

obj = BankAccount()
obj.display()

print(obj.accNo)