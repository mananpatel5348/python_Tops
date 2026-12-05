student_name = ["Manan", "aravi", "riya", "arpita", "miya"]

# without using map function and lambda function :

updated_name = []
def changeName():
    for name in student_name:
        updated_name.append(name.upper())

changeName()
print(updated_name)

# with using map function : 

def changeName(name):
    return name.upper()

result = list(map(changeName,student_name))
print(result)

# with map function and lambda function : 

result = list(map(lambda name:name.upper(),student_name))
print(result)