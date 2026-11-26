import mysql.connector
mydb=mysql.connector.connect (host='localhost',
    user='root',
    password='root123',
    database='Parking_Management_System'

)
mycursor = mydb.cursor()
# print("Database connected successfully!")
sql1 = 'CREATE TABLE IF NOT EXISTS Vehicles (vehicle_id INT PRIMARY KEY AUTO_INCREMENT,vehicle_number VARCHAR(20) UNIQUE NOT NULL,' \
'vehicle_type VARCHAR(20) NOT NULL,owner_name VARCHAR(50) NOT NULL)'
                  

sql2 = '''CREATE TABLE IF NOT EXISTS Parking_Slots (
    slot_id INT PRIMARY KEY AUTO_INCREMENT,
    slot_number VARCHAR(10) UNIQUE NOT NULL,
    vehicle_type VARCHAR(20) NOT NULL,
    status VARCHAR(20) DEFAULT 'Available'
)'''
sql3 = '''CREATE TABLE IF NOT EXISTS Parking_Records (
    record_id INT PRIMARY KEY AUTO_INCREMENT,
    vehicle_id INT,
    slot_id INT,
    entry_time DATETIME,
    exit_time DATETIME,
    parking_fee DECIMAL(10,2),
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id),
    FOREIGN KEY (slot_id) REFERENCES Parking_Slots(slot_id)
)'''
mycursor.execute(sql1)
mycursor.execute(sql2)
mycursor.execute(sql3)


while True:

    print('\n===== PARKING MANAGEMENT SYSTEM =====')
    print('Register Vehicle: 1\n View Vehicles: 2\nUpdate Vehicle: 3\nDelete Vehicle: 4\nView Available Slots: 5\n' \
    'Park Vehicle: 6\nView Parked Vehicles: 7\nVehicle Exit: 8\nView Parking History: 9\nExit: 10')
    choice=input('Enter your choice: ')
    if choice =='1':
         print('Vehicle Registration')
         vehicle_number=input('Eneter you vehicle number :')
         vehicle_type=input('Eneter the vehicle type :')
         owner=input('Eneter name of the owner :')
         sql='insert into Vehicles(Vehicle_number,vehicle_type,owner_name) values(%s,%s,%s)'
         val = (vehicle_number, vehicle_type, owner)
         mycursor.execute(sql, val)
         mydb.commit()
         print('Vehicle Registered Successfully!')
    elif choice == '2':

         print('\n===== REGISTERED VEHICLES =====')

         sql = 'SELECT * FROM Vehicles'

         mycursor.execute(sql)

         result = mycursor.fetchall()
         if result:
           for row in result:
            print('Vehicle ID:', row[0])
            print('Vehicle Number:', row[1])
            print('Vehicle Type:', row[2])
            print('Owner Name:', row[3])
            print('----------------------')
         else:
            print('No Vehicles Found')     
         
    elif choice == '3':
        id = input('Enter Vehicle ID: ')
        name = input('Enter New Owner Name: ')

        sql = 'UPDATE Vehicles SET owner_name=%s WHERE vehicle_id=%s'
        val = (name, id)

        mycursor.execute(sql, val)
        mydb.commit()

        if mycursor.rowcount > 0:
         print('Vehicle details updated successfully!')
        else:
         print('Vehicle ID not found!')

    elif choice == '4':
        id=input('Eneter the vehicle id: ')
        sql='delete from Vehicles where vehicle_id=%s'
        val=(id,)
        mycursor.execute(sql,val)
        mydb.commit()
        if mycursor.rowcount > 0:
          print('Vehicle deleted successfully!')
        else:
         print('Vehicle ID not found!')

    elif choice == '5':
        sql="select * from Parking_Slots where status = 'Available'"
        mycursor.execute(sql)
        result=mycursor.fetchall()
        if result:
            print('\n===== AVAILABLE PARKING SLOTS =====')
            for row in result:
              print('Slot ID:', row[0])
              print('Slot Number:', row[1])
              print('vehicle Type:', row[2])
              print('Status:', row[3])
              print('----------------------')
        else:
              print('No Available Parking Slots')  
    elif choice == '6':
            vehicle_number = input('Enter Vehicle Number: ')
            sql = 'SELECT vehicle_id, vehicle_type FROM Vehicles WHERE vehicle_number = %s'
            val = (vehicle_number,)
            mycursor.execute(sql, val)
            result = mycursor.fetchone()

            if result:

              vehicle_id = result[0]
              vehicle_type = result[1]
              print('Vehicle Found!')
              print('Vehicle ID:', vehicle_id)

              sql = "SELECT * FROM Parking_Slots WHERE status = 'Available'"
              mycursor.execute(sql)
              slots = mycursor.fetchall()

              if slots:

                print('\n===== AVAILABLE PARKING SLOTS =====')

                for row in slots:
                    print('Slot ID:', row[0])
                    print('Slot Number:', row[1])
                    print('Vehicle Type:', row[2])
                    print('Status:', row[3])
                    print('----------------------')

                slot_id = input('Enter Slot ID: ')
                sql = "SELECT * FROM Parking_Slots WHERE slot_id = %s AND status = 'Available'"
                val = (slot_id,)
                mycursor.execute(sql, val)
                slot = mycursor.fetchone()

                if slot:
                    if slot[2] == vehicle_type:
                        print('Parking Slot Selected Successfully!')
                        print('Selected Slot:', slot[1])
                    else:
                        print('Wrong Parking Slot Type!')

                else:
                    print('Invalid Slot ID or Slot Not Available!')

              else:
                print('No Available Parking Slots!')

            else:
              print('Vehicle Not Registered!')           
        

    # elif choice == '6':
    #         vehicle_number = input('Enter Vehicle Number: ')
    #         sql = 'SELECT vehicle_id, vehicle_type FROM Vehicles WHERE vehicle_number = %s'
    #         val = (vehicle_number,)
    #         mycursor.execute(sql, val)
    #         result = mycursor.fetchone()

    #         if result:
              
    #           vehicle_id = result[0]
    #           vehicle_type = result[1]
    #           print('Vehicle Found!')
    #           print('Vehicle ID:', vehicle_id)

    #           sql = "SELECT * FROM Parking_Slots WHERE status = 'Available'"

    #           mycursor.execute(sql)
    #           slots = mycursor.fetchall()

    #           if slots:

    #             print('\n===== AVAILABLE PARKING SLOTS =====')


    #             for row in slots:
    #              print('Slot ID:', row[0])
    #              print('Slot Number:', row[1])
    #              print('Vehicle Type:', row[2])
    #              print('Status:', row[3])
    #              print('----------------------')

    #             slot_id = input('Enter Slot ID: ') 
    #             sql = "SELECT * FROM Parking_Slots WHERE slot_id = %s AND status = 'Available'"
    #             val = (slot_id,)
    #             mycursor.execute(sql, val)
    #             slot = mycursor.fetchone()
    #             if slot:
    #                if slot[2] == vehicle_type:
    #                   print('Parking Slot Selected Successfully!')
    #                   print('Selected Slot:', slot[1])
    #                else:
    #                    print('Wrong Parking Slot Type!')



    #             else:
    #               print('No Available Parking Slots!')
    #           else:
    #             print('Invalid Slot ID or Slot Not Available!')

    #         else:
    #           print('Vehicle Not Registered!')

    elif choice == '7':
        print('View Parked Vehicles')

    elif choice == '8':
        print('Vehicle Exit')

    elif choice == '9':
        print('Parking History')

    elif choice == '10':
        print('Application Exited')
        break

    else:
        print('Invalid Input')
     
mydb.close()


