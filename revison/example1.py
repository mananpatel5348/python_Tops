class faculty:
    def __init__(self,name,department):
        self.name = name
        self.department = department

class student:
    def __init__(self,name,subject):
        self.name = name
        self.subject = subject

A = faculty("Anjali","software")
B = student("Manan","python")

print(A.name)
print(B.name)
