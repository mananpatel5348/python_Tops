"""
local variable : we can access inside the function block

global variable : we can access variable from anywhere in program
"""

score = 0

def addScore():
    score = 10
    print(score)

addScore()
print(score)

print("-------------------------------------------------------------")

score = 0
def addScore():
    global score
    score = 10
    print(score)

addScore()
print(score)