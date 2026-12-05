"""
control statments 

there are mainly 3 types of control statmnets 

1) conditional statement
2) looping statement
3) jumping statement



1) conditional statement :-

        i) if... statment
        ii) if-else statment
        iii) else-if statment
        iv) nested if statment
        v) match statment

"""

"""
if statment :-
        when condition goes true statment will execute 

        syntex : 

                if condition:
                    statment
"""

num = int(input("enter a number : "))
if num >= 50:
    print("number is above 50")


"""
if-else statment :-

    syntex :

        if condition:
            statment
        else:
            false statment

"""

num = int(input("enter a number : "))

if num >= 100:
    print("number is above 100")
else:
    print("number is below 100")