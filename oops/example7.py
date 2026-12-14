"""
multi-level inheritance :-
"""

class A:
    def __init__(self):
        self.num1 = 10
        self.num2 = 20

class B(A):
    def __init__(self):
        A.__init__(self)
        self.num3 = 30
        print(self.num1)

class C(B):
    def display(self):
        print(self.num1 + self.num2 + self.num3)

obj = C()
obj.display()