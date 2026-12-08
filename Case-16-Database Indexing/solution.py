import sqlite3
import time

connection=sqlite3.connect("customer.db")
cursor=connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS customers(
id INTEGER PRIMARY KEY, name TEXT,email TEXT)""")
cursor.execute("DELETE FROM customers")
for i in range(1,100001):
    cursor.execute("INSERT INTO customers(name,email) VALUES (?, ?)",(f"Customers {i}",f"customer{i}@gmail.com"))
connection.commit()
start=time.time()
cursor.execute("SELECT * FROM customers WHERE email=?",("customer99999@gmail.com",))
print("Without index:",cursor.fetchone())
print("Time:",time.time()-start)
cursor.execute("""CREATE INDEX IF NOT EXISTS idx_customer_email ON customers(email)""")
start=time.time()
cursor.execute("SELECT * FROM customers WHERE email=?",("customers99999@gmail.com",))
print("With index:",cursor.fetchone())
print("Time:", time.time()-start)
connection.close()