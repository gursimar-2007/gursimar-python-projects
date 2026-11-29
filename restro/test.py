import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="gursimar534@",
    database="bookvault"
)

if conn.is_connected():
    print("Connected to MySQL!")
cursor = conn.cursor()

query = """
INSERT INTO books (name, author, price)
VALUES (%s, %s, %s)
"""

values = ("Atomic Habits", "James Clear", 350)

cursor.execute(query, values)

conn.commit()

print("Book added successfully!")
cursor.execute("SELECT * FROM books")

result = cursor.fetchall()

for book in result:
    print(book)dddddff