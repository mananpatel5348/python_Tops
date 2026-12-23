"""
pip install psycopg2-binary
"""

"""
postgresql://neondb_owner:npg_FnSu3Hg6szwB@ep-icy-morning-bia4cymo-pooler.c-5.ap-southeast-1.
aws.neon.tech/neondb?sslmode=require&channel_binding=require
"""

import psycopg2

connection = psycopg2.connect(
    host = "ep-icy-morning-bia4cymo-pooler.c-5.ap-southeast-1.aws.neon.tech",
    user = "neondb_owner",
    database = "neondb",
    password = "npg_FnSu3Hg6szwB",
    port = 5432,
    sslmode = "require"
)

cur = connection.cursor()
print("successfully connected")

cur.execute("CREATE TABLE IF NOT EXISTS STUDENT (id serial primary key, name varchar(20), subject varchar(20),score int) ")

connection.commit()

def insertRecord():
    name = input("Enter your name :")
    subject = input("Enter your subject :")
    score = int(input("Enter your score :"))

    query = "insert into student (name, subject, score) values (%s,%s,%s)"
    args = (name,subject,score)

    cur.execute(query,args)

    connection.commit()
    print("successfully insertes !!")

def viewRecord():
    query = "select * from student"
    cur.execute(query)
    result = cur.fetchall()

    for data in result:
        print(data)

def deleteRecord():
    id = int(input("enter which want to remove id :"))
    query = "delete from student where id = %s"
    cur.execute(query,(id,))
    print("successfully deleted")

MENU = """
            press 1 for insert
            press 2 for view
            press 3 for delete
            press 4 for update
            press 5 for exite
"""
while True:
    print(MENU)

    choice = int(input("Enter your choice :"))

    if choice == 1:
        insertRecord()

    elif choice == 2:
        viewRecord()

    elif choice == 3:
        deleteRecord()

    else:
        break