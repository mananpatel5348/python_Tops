"""
[l1] = [element  loop  condition]
"""

# without using list comprehension

l1 = [34,56,78,55,51,21,45,68]

l2 = []
for element in l1:
    if element % 2 == 0:
        l2.append(element)
print(l1)
print(l2)

# with using filter function

l2 = list(filter(lambda element : element % 2 == 0, l1))
print(l2)

# with using list comprehension

l2 = [element for element in l1 if element % 2 == 0]
print(l2)

"""
example : fetch only more than 3 character name from given list
"""
l1 = ["ram","manan","riya","priya"]

l2 = [name for name in l1 if len(name) > 3]
print(l2)