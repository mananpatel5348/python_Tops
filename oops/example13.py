"""
getter and setter method
"""
class student:
    def __init__(self,id,name):
        self.id = id
        self.name = name

    # getter and setter

    def setId(self,id):
        self.id = id

    def gatID(self):
        return self.id

    def setName(self,name):
        self.name = name

    def getName(self):
        return self.name


obj = student(11,"jash")

print(obj.id)
print(obj.name)

obj.setId(51)
obj.setName("Manan")
print("-----------------")
print("change data")
print(obj.id)
print(obj.name)