def greatings(time):
    if time == "12AM - 4AM":
        print("good night !")
    elif time == "4AM - 12PM":
        print("Good morning !")
    elif time == "12PM - 4PM":
        print("Good Afternoon !")
    elif time == "4PM - 8PM":
        print("Good Evening !")
    else:
        print("Good night !")

greatings("12AM - 4AM")
greatings("4AM - 12PM")
greatings("12PM - 4PM")
greatings("4PM - 8PM")
greatings("8PM - 12AM")

"""
3) function with parameter and with return type :-

        def funname(parameters):
            return value
"""

def operations(value1,value2):
    return value1 + value2

print(operations(10,20))
print(operations(13,23))

"""
4) function without parameter and with return type
"""

def addition():
    num1 = int(input("Enter num 1 : "))
    num2 = int(input("Enter num 2 : "))

    ans = num1 + num2
    return ans

print(addition())
