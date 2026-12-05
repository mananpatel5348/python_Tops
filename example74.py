"""
module : collection of code , collection of functions we can use as per our requirements

module : whwnever we want to use our own code in another file we can create our own module

    there are 3 types of modules are there :

        1) inbuilt module
        2) userbuilt module
        3) thirdparty modules

    E.g :- random, math, os .....
"""
import random

number = random.randint(1,100)
print(number)

number = random.random()
print(number)

subject = ["python", "java", "flutter", "node js"]
print(random.choice(subject))