import sqlite3

class Book:
    tablename = "Books"

    def __init__(self, title, genre, author, id=None):
        self.id = id
        self.title = title
        self.genre = genre
        self.author = author

    @classmethod
    def get(cls, id):
        conn = sqlite3.connect("data.db")
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {cls.tablename} WHERE id = ?", (id,))
        data = cursor.fetchone()
        conn.close()

        if data:
            return Book(title=data[1], genre=data[2], author=data[3], id=data[0])
        return None

    def create(self):
        conn = sqlite3.connect("data.db")
        cursor = conn.cursor()
        cursor.execute(
            f"INSERT INTO {self.tablename} (title, genre, author) VALUES (?, ?, ?)",
            (self.title, self.genre, self.author)
        )
        conn.commit()
        conn.close()

    def update(self):
        conn = sqlite3.connect("data.db")
        cursor = conn.cursor()
        query = f"UPDATE {self.tablename} SET title = ?, genre = ?, author = ? WHERE id = ?"
        params = (self.title, self.genre, self.author, self.id)
        cursor.execute(query, params)
        conn.commit()
        conn.close()

    @classmethod
    def delete(cls, id):
        conn = sqlite3.connect("data.db")
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {cls.tablename} WHERE id = ?", (id,))
        conn.commit()
        conn.close()
