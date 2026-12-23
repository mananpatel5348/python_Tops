"""
postgresql://neondb_owner:npg_pg23ENbCoAVk@ep-fragrant-dust-bnxqtsru-pooler.c-10.us-east-2.
aws.neon.tech/neondb?sslmode=require&channel_binding=require
"""

import psycopg2

connection = psycopg2.connect(
    host = "ep-fragrant-dust-bnxqtsru-pooler.c-10.us-east-2.aws.neon.tech",
    user = "neondb_owner",
    password = "npg_pg23ENbCoAVk",
    database = "neondb",
    sslmode= "require"
)

cur = connection.cursor()
print("successfully connected")

cur.execute("CREATE TABLE IF NOT EXISTS EMPLOYEE (id serial primary key, name varchar(20), department(20),salary int)" )
connection.commit()

def insertrecord():
    name=input("enter your name :")
    subject=input("enter a subject:")
    score=int(input("entrer a socre:"))

    query="insert into students (name, subject,score)values(%s,%s,%s)"
    args=(name,subject,score)

    cur.execute(query,args)

    connection.commit()
    print("sucessfullly inserted")

def viewRecord():
    query="select * from student"
    cur.execute(query)
    result=cur.fetchall()


    for data in result:
        print(data)


MENU = ("""
            press 1 for insert
            press 2 for view
            press 3 for update
            press 4 for delete
            press 5 for exit
""")

choice = int(input("Enter your choice :"))

if choice==1:
    insertrecord()


elif choice==2:
    viewRecord()