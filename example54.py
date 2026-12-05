"""
expected output : 

students = {
    101 :
    {
        "name" : "aaa",
        "subject" : "python"
    },

    102 :
    {
        "name" : "aaa",
        "subject" : "python"
    },

    103 :
    {
        "name" : "aaa",
        "subject" : "python"
    },
}
"""

main_dict = {}
status = True
while status:
    sub_dict = {}
    roll_no = int(input("enter your roll number : "))
    name = input("enter your name : ")
    subject = input("enter your subject :")

    sub_dict["name"] = name
    sub_dict["subject"] = subject

    main_dict[roll_no] = sub_dict

    print(main_dict)

