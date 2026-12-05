"""
jumping statement :

There are mainly 3 jumping statement

1) break
2) continue
3) pass

1] break : break the loop 

syntex : break

2] continue : skip the statement 

syntex : continue

3] pass : nothing to display

syntex : pass
"""

for i in range(1,6):
    num = int(input("enter a number : "))
    if num <= 0:
        break
    print(f"{num} is valid number")