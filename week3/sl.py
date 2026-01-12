import sqlite3
conn=sqlite3.connect("says.db")
cursor=conn.cursor()
cursor.execute("select * from users")
user= cursor.fetchall()
for us in user:
    print(us)
conn.close()