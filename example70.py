# without using list comprehension

l1 = [10,15,29,53,34,84]

new_l1 = []

for element in l1:
    new_l1.append(element + 5)
print(l1)
print(new_l1)

# with using map 

result = list(map(lambda element:element + 5 ,l1))
print(result)

# with using list comprehension

l2 = [element + 5 for element in l1]
print(l2)