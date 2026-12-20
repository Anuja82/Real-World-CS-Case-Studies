Case 21-Cache Expiration(TTL)

Overview
Cache Expiration is a technique used to remove or invalidate cached data after a specific period.
TTL stands for Time To Live. It defines how long cached data remains valid.

In this case study, we use Python to creates a simple cache system with expiration.

Real-World Scenario
Imagine an online shopping website storing product prices in a cache.

If the cached price becomes outdated, the system should stop using that data after a certain time.
 TTL helps ensure that cached information does not remain valid forever.

 Concept Covered
 ** Cache Expiration
 ** Time To Live(TTL)
 ** Cache Storage
 ** Cache HIT
 ** Cache MISS
 ** Time-based Expiration
 ** Python Dictionaries

 Technologies Used
 ** Python
 ** time module

How it Works
1. create a dictionary to store cached data.
2. Store product information with an expiration time.
3. Use time.time() to calculate the expiry time.
4. Retrieve data before expiration.
5. Display Cache HIT if the data is still valid.
6. Display Cache Expired and delete the data if the TTL has passed.

Key Learning
TTL helps applications manage cached data by automatically treating old data as invalid after a specified period.