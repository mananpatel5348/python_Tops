"""
map function :- map function perform specific option on each element and iterate
                specific operation 

                student_score = [45,56,23,45,67]

        syntax : 
            result = map(function,iterator)
"""

# with normal function or regular function :

student_score = [45,56,23,45,67]

new_score = []

def addNew_score():
    for score in student_score:
        update_score = score + 5
        new_score.append(update_score)

addNew_score()
print(new_score)


# with using regular function and map function :

student_score = [45,56,23,45,67]
new_score = []

def addScore(score):
    return score + 5
result = list(map(addScore,student_score))
print(result)

# add +5 score with map function and lambda function :

student_score = [45,56,23,45,67]
new_score = []

result = list(map(lambda score:score+5,student_score))
print(result)