Case 17 - API Pagination

Problem Statement
Application such as e-commerce website may contain thousands of product records.

Returning all records in a single API response can increase response size and affect application performance.

API Pagination solves this problem by dividing large datasets into smaller pages and returning only the requested records.

Objective
To implement a single pagination mechanism using Python to retrieve records page by page.

Concepts Used
** python Functions
** Lists
** Lists Slicing
** Pagination
** Page Number
** Page Size
** Total Pages
** Offset Calculation

How It Works
1. create a sample product database.
2. Set the page size to 3 products.
3. Calculate the total number of pages.
4. Calculate the starting position using the page number and page size.
5. calculate the ending position.
6. Retrieve products using list slicing.
7. Display the products page by page.

Pagination Example
Suppose there are 10 products with a page size of 3.

Real-World Applications
** E-Commerce websites
** Social media platform
** REST APIs
** Product listing applications
** Customer management systems

Key Learning
Learned how pagination divides large datasets into smaller pages and retrieves records efficiently using page numbers and page sizes.

Technology 
Python
