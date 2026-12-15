Case 18 - Message Queue System

Overview
A Message Queue system allows applications to store tasks temporarily and process them asynchronously.

In this case study, we simulate an order-processing system using Python's built-in queue module.

Real-World Scenario
In an e-commerce application, multiple customer orders may arrive at the same time. Instead of processing every order immediately, the application can place orders in a queue and process them one by one.

Concepts Covered
** Message Queue
** Producer and Consumer
** FIFO(First In, First Out)
** Queue Operations
** Asynchronous Task Processing

Technologies Used
** Python
** Queue module

How It Works
1. The producer adds orders to the queue using put()
2. The queue stores the orders.
3. The consumer retrieves orders using get()
4. Each order is processed in FIFO order.
5. task_done() marks a retrieved task as completed.

Key Learning
A message queue helps applications seprate task creation from task processing. This makes background processing easier to manage.
