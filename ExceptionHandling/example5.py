"""
try : to contain error block

except : to contain error handling block

else : only execute when there is no exception in code

finally : always execute
"""

try:
    num1 = int(input("Enter number 1 :"))
    num2 = int(input("Enter number 2 :"))
    
    ans = num1 / num2
except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("invalid input")
else:
    print(ans)
finally:
    print("Thank you for using this app !")