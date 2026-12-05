t = (10,20,30)

#t[0] = 1001
#print(t)

l1 = list(t)
l1[0] = 1001

t = tuple(l1)
print(t)