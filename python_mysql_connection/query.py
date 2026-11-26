import mysql.connector
mydb=mysql.connector.connect(
    host='localhost',user='root',password='root123',database='py_online'
)
mycursor=mydb.cursor()
while True:
    print('Insert Data:1\nView Daata:2\nUpdate Data:3\nDelete Data:4\nExit:5')
    choice=input('Enter your choice:')
    if choice=='1':
        name=input('Enter your name :')
        age=input('Enter your age :')
        address=input('Enter your address:')
        sql='insert into teacher(name,age,address) values(%s,%s,%s)'
        val=(name,age,address)
        mycursor.execute(sql,val)
        mydb.commit()
        print('Data added successfully')
    elif choice=='2':
        sql='select * from teacher'
        mycursor.execute(sql)
        re=mycursor.fetchall()
        if re:
            print('Teacher details')
            for i in re:
                print(i)
        else:
            print('No Data')    
    elif choice=='3':
             

             id=int(input('Enter your id :'))
             name=input('Enter your name :')
             age=input('Enter your age :')
             address=input('Enter your address :')

             sql='update teacher set name=%s,age=%s,address=%s where teacher_id=%s'
             val=(name,age,address,id)

             

             mycursor.execute(sql,val)
             mydb.commit()
 
             print('Updated Successfully')        
    
    elif choice=='4':
        id=input('Enter the id:')
        sql='delete from teacher where teacher_id=%s'
        val=(id,)
        mycursor.execute(sql,val)
        mydb.commit()
        print('Sucessfully deleted')
    elif choice=='5':
        print('Option Exited')
        break
    else:
        print('Invalid Input')
mydb.close()