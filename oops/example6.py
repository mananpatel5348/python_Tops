class Resource:
    def __init__(self):
        self.data = 9598

class Utility(Resource):
    def display(self):
        print(self.data)

obj = Utility()
obj.display()