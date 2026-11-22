Case 11 - Database Connection Pooling

Overview
This project demonstrates how database connection pooling helps manage and reuse a limited number of database connections when multiple users access an application simultaneously.

Real-World Scenario
An online shopping application receives requests from multiple users at the same time. Creating a new database connection for every request
can consume resources and reduce performance. Connection pooling solves this problem by reusing available connections.

Concepts Covered
**Database Connection Pooling
**Resource Management
**Multithreading
**Concurrent User Requests
**Queue Management
**Connection Reusability
**Backend Performance

Technologies Used
** Python
** Queue Module
** Time Module

How it Works

1. Creates a connection pool with three database connections.
2. Simulates ten users requesting database connections.
3. Assigns an available connection to each user.
4. Makes users wait when all connections are occupied.
5. Returns connections to the pool after database operations.
6. Reuses the available connections for other users.

Expected Result
Ten users complete their database operations using only three reusable connections. Only three users can use a connection simultaneously.

Learning Outcome
Learned how connection pooling manages database resources efficiently and supports multiple concurrent users without creating unlimited connections.

Note
This project is a Python simulation of database connection pooling using a queue. It does not establish connections to an actual database.