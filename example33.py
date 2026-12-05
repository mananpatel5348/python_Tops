"""
string : string is a collection of characters 
    string which is represented by single quotes or double quotes

    e.g :- name = "manan"
          choice = 'abc'
"""

s1 = "python"
print(s1)

print(len(s1))

# without using len function

count = 0
for i in s1:
    count += 1

print("length = ",count)