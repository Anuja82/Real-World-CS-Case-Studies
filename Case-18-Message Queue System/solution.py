import queue
message_queue=queue.Queue()
orders=["Order 101","Order 102","Order 103"]
for order in orders:
    message_queue.put(order)
    print("Added to queue:",order)
print("\nProcessing orders...")
while not message_queue.empty():
    order=message_queue.get()
    print("Processing:",order)
    message_queue.task_done()
print("\nAll orders processed!")