"""
accept 2 numbers from user
"""

try:
    num1 = int(input("Enter number 1 :"))
    num2 = int(input("Enter number 2 :"))

    ans = num1 + num2
    print(ans)
except:
    print("Invalid input")