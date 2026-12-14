"""
multilevel inheritance :-
"""

class parent1:
    def __init__(self):
        self.num1 = 10

class parent2:
    def __init__(self):
        self.num2 = 20

class child(parent1,parent2):
    def __init__(self):
        parent1.__init__(self)
        parent2.__init__(self)
    def addition(self):
        self.ans = self.num1 + self.num2
        print(self.ans)

obj = child()
obj.addition()