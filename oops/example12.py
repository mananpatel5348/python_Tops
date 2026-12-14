"""
__ in prefix which is make to private specific data member
"""

class product:
    def __init__(self):
        self.mobile = 20000
        self.__laptop = 70000

    def display(self):
        print("Mobile :",self.mobile)
        print("laptop :",self.__laptop)

    def changePrice(self,laptop_amount,mobile_amount):
        self.__laptop = laptop_amount
        self.mobile = mobile_amount

obj = product()
print(obj.mobile)
obj.changePrice(150000,55000)
print("change price :")
obj.display()