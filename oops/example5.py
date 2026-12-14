"""
single level inheritance :
"""

class parent:
    def display_parent(self):
        print("parents class method invoke")

class child(parent):
    def display_child(self):
        print("child class method invoke")

# note :- always create object of child class

obj = child()
obj.display_parent()
obj.display_child()