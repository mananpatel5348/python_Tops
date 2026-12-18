"""
method overriding :-
"""

class parent:
    def display(self):
        print("parent class display method invoke")

class child(parent):
    def display(self):
        parent.display(self)
        print("child class is here")

obj = child()

obj.display()