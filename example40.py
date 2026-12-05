"""
collection : collection is a set of diffrent diffrent data type

    there are mainly 4 types :

        1 ) list

        2 ) tuple

        3) set

        4) dictionary

-----------------------------------------------------------------------------------

list : list is a collection data type which is store similar data elements

list which is represented by [] braces

        l1 = []
"""

l1 = []
print(l1)

"""
list which is contain similar and dis-similar data elements 
list index always start from zero .
"""

l1 = ["python","java","php","flutter"]

print(l1)

print(l1[0])

for item in l1:
    print(item)

"""
------------------------------------------------------------------------------------
there are 3 ways to add new elements in existing list

1) append()

2) extend()

3) insert()

---------------------------------------------------------------------------------------
= > append() :- when we want to add new elemnets at end of the list at that
                time we can use append() method

        syntex : list.append(new_element)

"""

l1 = []

print(l1)

l1.append(1001)
l1.append(1002)

print(l1)