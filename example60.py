"""
*args  vs  **kwargs

args : arguments as a parameter 
kwargs : key with argument

args : tuple as a parameter 
kwrgs : dictionaery as a parameter
"""

def addition(*args):
    sum = 0
    for element in args:
        sum += element

    print(sum)

addition(1,2,3,4,4,5)


def addition(**kwargs):
    for k,v in kwargs.items():
        print(f"{k} = {v}")

addition(name = "Manan", subject = "python", score = 90)