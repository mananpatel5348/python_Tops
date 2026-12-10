class Student:
    def addStudent(self,name,subject):
        self.name = name
        self.subject = subject

    def viewStudent(self):
        print(f"name : {self.name}")
        print(f"subject : {self.subject}")

s1 = Student()
s1.addStudent("Manan","python")
s1.viewStudent()