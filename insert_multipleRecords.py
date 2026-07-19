import mysql.connector as mydbconnection
from mysql.connector import Error
#connect to your database, double check the user and password are correct
try:
    conn = mydbconnection.connect(database='usersdb', user='root',password='root', port ='3306')
# the table name laptop and column names 
    mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
                           VALUES (%s, %s, %s, %s) """
# values inserted into the laptop table
    records_to_insert = [(4, 'HP Pavilion Power', 1999, '2019-01-11'),
                         (5, 'MSI WS75 9TL-496', 5799, '2019-02-27'),
                         (6, 'Microsoft Surface', 2330, '2019-07-23'),
                         (7,  'Macbook Pro', 2026, '2026-03-04')]
    
    cursor = conn.cursor()
    cursor.executemany(mySql_insert_query, records_to_insert)
    conn.commit()
    print(cursor.rowcount, "Record inserted successfully into Laptop table")
#return this if there is connection error(always debug errors)
except Error as error:
    print("Failed to insert record into MySQL table {}".format(error))
#when done close the connection to save resources
finally:
    if conn.is_connected():
        cursor.close()
        conn.close()
        print("MySQL connection is closed")
