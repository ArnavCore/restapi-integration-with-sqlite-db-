import sqlite3 as sq
conn = sq.connect("students.db")
cursor = conn.cursor()
cursor.execute(
    '''
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)


    '''
)

conn.commit()
conn.close()