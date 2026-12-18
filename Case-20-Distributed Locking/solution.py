import threading
import time
seat_booked=False
seat_lock=threading.Lock()
def book_seat(user):
    global seat_booked
    print(user,"is trying to book the seat")
    with seat_lock:
        if not seat_booked:
            print(user,"is booking the seat...")
            time.sleep(2)
            seat_booked=True
            print(user,"successfully booked the seat!")
        else:
            print(user,"failed! Seat is already booked.")
user1=threading.Thread(target=book_seat,args=("User 1",))
user2=threading.Thread(target=book_seat,args=("User 2",))
user1.start()
user2.start()
user1.join()
user2.join()
print("\nFinal Seat Status:",seat_booked)