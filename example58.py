"""
function : function is a block of code are used to again and again

    function which is represented by def keywoed 

    using of function we can save our time.

    step 1 : funtion defination
    step 2 : function calling

1 ) function defination : 

    syntax : 

    def <fun name>():
    // block of code

2 ) function calling :

    syntax : 
        funname()
"""

def greating():  # function define
    print("good morning !")

greating() # function calling

"""
types of function 

there are mainly 2 types of function 

1) built-in function

2) user define function

1) built-in function :- predefined by python
    e.g :- print(), len(), input() etc ....

2) user define function :- which is created by user as per requirement 
"""

"""
function categories :-

there are 4 categories of functions

1) function without parameter and without return type :-

    syntax :- 
        def funname():
            block of statment

2) function with parameter and witout return type :-

    syntax :-
        def funname(parameter):
            pass
"""

def greating(name): # arguments
    print(f"hello {name}, Good morning !")

greating("Manan") # parameter
greating("Miya khalifa")

