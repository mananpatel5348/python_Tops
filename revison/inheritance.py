"""
inheritance :- 
        derivaed one data type value to another data type

        1) single
        2) multilevel
        3) multiple
        4) hierarchical
        5) hybrid


                            TOPS
                              |(31 st)
                ---------------------------------
                |               |               |
                cg             sg             maninagar
                |               |               |
                1-2            3-4              4-5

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