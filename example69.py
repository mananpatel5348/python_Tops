"""
list comprehension :- this is a sorter way to express list

syntax : 
    var = [element  loop]
"""

# without list comprehension

l1 = []
for i in range(1,11):
    l1.append(i)
print(l1)

# with using list comprehension

l1 = [i for i in range(1,11)]
print(l1)
