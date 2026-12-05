f = open("example3.py","r")

data = f.read()
print(data)

print("--------------------------------------------------------------------------------")

a = open("example77.py","r")

data = a.readline()
print(data)

print(f"no of lines : {len(data)}")