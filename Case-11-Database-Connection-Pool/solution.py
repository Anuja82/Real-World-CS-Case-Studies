import threading
import time
from queue import Queue

connection_pool=Queue(maxsize=3)
for i in range(1,4):
    connection_pool.put(f"Database Connection {i}")
def handle_user(user):
    print(f"{user} is requesting a database connection...")
    connection=connection_pool.get()
    print(f"{user} acquired {connection}")
    time.sleep(2)
    print(f"{user} completed database operation.")
    connection_pool.put(connection)
    print(f"{user} released {connection}\n")
threads=[]
for i in range(1,11):
    thread=threading.Thread(target=handle_user,args=(f"User {i}",))
    threads.append(thread)
    thread.start()
for thread in threads:
    thread.join()
print("All users completed their operations.")
print("Database connection pool is available again.")