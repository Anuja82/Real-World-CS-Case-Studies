Case 20 - Distributed Locking

Overview
Distributed Locking is a technique used to ensure that only one process can access a shared resource at a time.

In this case study, we simulate a movie-seat booking system using Python threading and locks.

Real-World Scenario
Imagine two users trying to book the same movie seat at the same time. Without proper locking, both users might book the same seat.

A lock helps prevent this problem by allowing only one thread to access the critical section at a time.

Concept Covered
** Distributed LOcking
** Thread Synchronization
** Race condition
** Shared Resources
** Python Threading
** Lock Acquisition and Release

Technologies Used
** Python
** Threading Module
** Time module

How It Works
1. Create a shared movie-seat status.
2. create a lock using threading.Lock().
3. Two users attempt to book the same seat.
4. The lock allows only one thread to enter the booking section at a time.
5. The first user books the seat.
6. The second user finds the seat already booked.
