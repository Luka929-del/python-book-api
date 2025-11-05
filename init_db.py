import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS Books(id INTEGER PRIMARY KEY, title TEXT, genre TEXT, author TEXT)")
cursor.execute("INSERT INTO Books VALUES(NULL, 'Some Book', 'Comedy', 'John Doe')")
conn.commit()
conn.close()