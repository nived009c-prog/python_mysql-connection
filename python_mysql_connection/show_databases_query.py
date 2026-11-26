import mysql.connector
mydb=mysql.connector.connect(
    host='localhost',user='root',password='root123'
)
mycursor=mydb.cursor()
mycursor.execute('show databases')
for i in mycursor:
    print(i)
mydb.close()