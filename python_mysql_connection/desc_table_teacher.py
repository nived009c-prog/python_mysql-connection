import mysql.connector
mydb=mysql.connector.connect(
    host='localhost',user='root',password='root123',database='py_online'
)
mycursor=mydb.cursor()
sql='desc teacher'
mycursor.execute(sql)
for i in mycursor:
    print(i)

mydb.close()
