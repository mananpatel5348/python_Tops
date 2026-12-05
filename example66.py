"""
find out even numbers for given list :
"""
numbar_list = [12,34,22,45,33,87,67]

# without using filter function 

even_list = []

def findEven():
    for num in numbar_list:
        if num % 2 == 0:
            even_list.append(num)

findEven()
print(even_list)

# with using filter function and reg function

def findEven(number):
    if number % 2 == 0:
        return number

result = list(filter(findEven,numbar_list))
print(result)

# with using filter and lambda function 

result = list(filter(lambda number : number % 2 == 0,numbar_list))
print(result)
