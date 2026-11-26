import mysql.connector
mydb=mysql.connector.connect(
    host='localhost',user='root',password='root123',database='py_online'
)
# mycursor=mydb.cursor()
# sql='insert into teacher(name,age,address) values(%s,%s,%s)'
# val=('Meera',32,'kochi')
# mycursor.execute(sql,val)
# mydb.commit()
# mydb.close()


# mycursor=mydb.cursor()
# sql='insert into teacher(name,age,address) values(%s,%s,%s)'
# val=[
#     ('Shifana',30,'mlprm'),('Manju',28,'kozhikode'),('Aleena',26,'mlprm')
# ]
# mycursor.executemany(sql,val)
# mydb.commit()
# mydb.close()


mycursor=mydb.cursor()
# sql='update teacher set name=%s where teacher_id=%s'
# val=('Meera S Nair',2)
# mycursor.execute(sql,val)
sql='delete from teacher where teacher_id=%s'
val=(3,)
mycursor.execute(sql,val)
mydb.commit()
mydb.close()

