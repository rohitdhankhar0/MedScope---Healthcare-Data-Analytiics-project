from database import add_user
import sqlite3

token = add_user("Ayush", "Ayu@1705", "superadmin", "ayushdhaka147123@gmail.com","None")

conn = sqlite3.connect("healthcare.db")
cursor = conn.cursor()
cursor.execute("UPDATE users SET verified = 1 WHERE username='Ayush'")
conn.commit()

print("Admin created and force verified")