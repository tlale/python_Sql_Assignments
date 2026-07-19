import sqlite3
connection = sqlite3.connect("Registration_DB.db")
cursor = connection.cursor()
#create the user table
cursor.execute("""
CREATE TABLE IF NOT EXISTS user(
               username VARCHAR(100) NOT NULL,
               password VARCHAR(50) NOT NULL,
              email VARCHAR(30) NOT NULL)
               """)

    #inserting initial user data    
def insert_user(username, password, email):  
   connection = sqlite3.connect("Registration_DB.db")
cursor = connection.cursor()

cursor.execute(
   "INSERT INTO user(username,password,email) VALUES(%s, %s, %s)",
   (username, password, email)
)

connection.commit()

print("Database Successfully Created! ")

connection.close()

#values to insert in to the User Table
insert_user('ywbaek@perscholas.org', 'young', 'letsgomets')
insert_user('mcordon@perscholas.org', 'marcial', 'perscholas')
insert_user('mhaseeb@perscholas.org', 'haseeb', 'platform')

#get all users method()
def get_all_users():
   connection = sqlite3.connect("Registration_DB.db")
   cursor = connection.cursor()

   cursor.execute("SELECT FROM user")

   users = cursor.fetchall()

   for user in users:
      print("Username:", user[0])
      print("Password:", user[1])
      print("Email:", user[2])
      print()

      connection.close()

      get_all_users()

      #get_user_by_name(name) Method
      def get_user_by_name(username):

       connection = sqlite3.connect("Registration_DB.db")
       cursor = connection.cursor()

      cursor.execute(
        "SELECT email, password FROM user WHERE username=?",
        (username,)
    )

      user = cursor.fetchone()

      if user:
        print("Email:", user[0])
        print("Password:", user[1])
      else:
        print("User not found.")

      connection.close()
      get_user_by_name("young")

      #validate_user(email, password)
      def validate_user(email, password):

       connection = sqlite3.connect("Registration_DB.db")
      cursor = connection.cursor()

      cursor.execute(
        "SELECT * FROM user WHERE email=? AND password=?",
        (email, password)
    )

      user = cursor.fetchone()

      connection.close()

      if user:
        return True

      return False
   
   print(validate_user("ywbaek@perscholas.org", "letsgomets"))

   #update_user(email, username, password)
   def update_user(email, username, password):

    connection = sqlite3.connect("Registration_DB.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE user
        SET username=?, password=?
        WHERE email=?
        """,
        (username, password, email)
    )

    connection.commit()

    success = cursor.rowcount > 0

    connection.close()

    return success
   
   update_user(
    "ywbaek@perscholas.org",
    "Young Baek",
    "newpassword"
)

get_all_users()