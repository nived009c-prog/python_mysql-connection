import mysql.connector
mydb=mysql.connector.connect(
    host='localhost',user='root',password='root123',database='py_online'
)
mycursor=mydb.cursor()
sql='create table teacher(teacher_id int auto_increment primary key,name varchar(90),age int,address varchar(90))'
mycursor.execute(sql)
mydb.close()