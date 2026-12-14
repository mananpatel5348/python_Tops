"""
python does not support method overloading beacuse of ambiguity
"""

class sample:
    def display(self):
        print("this is display 1 method")

    def display(self,name):
        print("this is display 2 method",name)

obj = sample()
obj.display("Manan")

