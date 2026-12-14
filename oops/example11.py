class BankAccount:
    def __init__(self):
        self.accName = "Manan"
        self.__accNo = 123456789

    def display(self):
        print(self.accName)
        print(self.__accNo)

obj = BankAccount()
obj.display()

#print(obj.__accNo) "__" lagane se ye private ban jata he tab ye work nahi karega 