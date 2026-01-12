import sqlite3
conn=sqlite3.connect('example.db')
cursor=conn.cursor()
cursor.execute('''create table if not exists cc(
                name text)''')
cursor.execute("insert into cc(name)values('jay')")
conn.commit()
cursor.execute('select * from cc')
print(cursor.fetchall())
conn.close()