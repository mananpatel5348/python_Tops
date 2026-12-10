class Student:
    def __init__(self):
        print("welcome to tops technologies")

    def display(self,name):
        print(f"hello {name}")

s1 = Student()
s1.display("manan")

s2 = Student()
# yaha pe hamne s2 ka display function call nahi karvaya toh vaha pe only welcome vala
# msg hi show hoga koi bhi name print karvana ho to s2 ko bhi display karvana padega 