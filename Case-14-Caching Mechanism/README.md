Case 14 - Caching Mechanism

Problem Statement
In applications like e-commerce websites, users frequently request the same product information.

Fetching the same data repeatedly from a database can increase database load and slow down application performance.

Caching helps solve this problem by temporarily storing frequently accessed data for faster retrieval.

Objective
To implement a simple caching mechanism using a Python dictionary

Concepts Used 
** Python Classes and objects
** Dictionary
** Conditional Statements
** Cache Hit
** Cache Miss
** Database Simulation

How it works
1. Create an empty cacahe.
2. Recieve a product request.
3. Check whether the product exists in the cache.
4. If available, retrieve the product from the cache.
5. If unavailable , fetch the product from the database.
6. Store the retrieved product in the cache for future requests.

Cache Hit and Cache Miss
** Cache Hit: requested data is already available in the cache.
** Cache Miss: requested data is not available in the cache, so it must be fetched from the database.

Real-World Applications
** E-commerce websites
** Social Media applications
** Web applications
** Database systems
** Frequently accessed API responses

Key Learning
Learned how caching reduces repeated database queries and improve data retrieval efficiency