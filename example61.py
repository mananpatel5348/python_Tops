"""
lambda function : function without any name it's called lambda function

    in python using of lambda keyword we can define lambda function 

        syntax : 
            var = lambda args : expression 

note :- lambda is a sorter way to write a function 
        we can't pass multiple expression but we can pass as many as aeguments
"""

# regular function :-
def addition(num1,num2):
    return num1 + num2
print(addition(10,30))

# lambda function :-
a = lambda num1, num2 : num1 + num2

print(a(10,30))

x = lambda a : a * a
num = int(input("enter a number : "))
ans = x(num)

print(ans)