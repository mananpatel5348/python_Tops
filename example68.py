employee_details = [
    {"name" : "manan", "age" : 22, "department" : "IT", "salary" : 100000},
    {"name" : "riya", "age" : 21, "department" : "IT", "salary" : 10000},
    {"name" : "priya", "age" : 26, "department" : "sales", "salary" : 50000},
    {"name" : "jash", "age" : 22, "department" : "IT", "salary" : 70000},
    {"name" : "mayank", "age" : 22, "department" : "sales", "salary" : 60000},
]

age_filter = list(filter(lambda employee : employee["age"] > 22, employee_details))
print(age_filter)

result = list(filter(lambda employee : employee["salary"] > 50000 and employee["age"] >= 22 and employee["department"] == "IT" ,employee_details))
print(result)