quiz = {
    1 : {
        "que" : "what is most popular programming language ?",
        "ans" : "python"
    },

    2 : {
        "que" : "who is prime minister in india ?",
        "ans" : "narendra modi"
    },

    3 : {
        "que" : "full form of html ?",
        "ans" : "hyper text markup language"
    }
}

print(quiz)

print(len(quiz))

print(quiz[1])

for i in range(1,len(quiz)+1):
    print(f"que.  ({i})  {quiz[i]["que"]}")
    ans = input("enter your answer : ")
    if ans == quiz[i]["ans"]:
        print("correct answer !")
    else:
        print("wrong answer !")