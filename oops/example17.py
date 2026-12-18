class faculty:
    def __init__(self,name,department):
        self.name = name
        self.department = department

    def display(self):
        print(self.name)
        print(self.department)

class college(faculty):
    def __init__(self, collageName, faculty):
        self.collageName = collageName
        self.faculty = faculty

    def displayClgInfo(self):
        print(self.collageName)
        print(self.faculty.name)
        print(self.faculty.department)


f1 = faculty("Manan", "IT")

c1 = college("tops",f1)

c1.displayClgInfo()