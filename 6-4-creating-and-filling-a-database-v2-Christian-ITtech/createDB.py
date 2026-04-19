import sqlite3
conn = sqlite3.connect('people.db')# Add the name of your database inside the quotes
cursor = conn.cursor()
### Add SQL to define your table inside the quotes below
cursor.execute('''CREATE TABLE users (
               user_id  integer   primary key   autoincrement,
               username TEXT,
               password TEXT,
               auth_level integer
                )''')
conn.commit()
conn.close()
# Add the name of your database in the quotes below
print("Database '' created successfully.")