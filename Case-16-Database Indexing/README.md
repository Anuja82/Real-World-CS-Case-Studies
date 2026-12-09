Case 16- Database Indexing
Problem Statement
In applications such as e-commerce websites, databases may contain thousands or millions of customer records.

Searching for a specific customer can require scanning many records, which may affect query performance.

Databse indexing helps improve data retrieval speed by creating an index on frequently searched columns.

Objective
To implement and compare database search performance with and without an additional index using Python and SQLite.

Concepts Used
** Python
** SQLite Database
** SQL Queries
** Database Indexing
** CREATE INDEX
** SELECT Statement
** Query Execution Time
** Performance Comparison

How it Works
1. Connect to an SQLite database.
2. Create a customer table.
3. Insert 100000 customer records.
4. Search for a customer using the email column without an additional index.
5. Create an index on the email column.
6. Execute the same search query again.
7. Compare the query execution times.

SQL Indexing
The following SQLite to use the index when searching by email.


