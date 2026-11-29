Case 12 - Circuit Breaker Pattern

Problem Statement
In real-world applications, services such as payment gateways may become unavailable due to server failures or network problems.

Repeatedly sending requests to a failing service wastes resources and can affect application performance.

The Circuit Breaker Pattern temporarily stops requests when a service fails repeatedly.

Objective
To implement a simple Circuit Breaker Pattern using Python to prevent repeated requests to a failing service.

Concepts Used
** Python Class and Objects
** Exception Handling
** Circuit Breaker Pattern
** Failure Counting
** Time Management
** Service Recovery

Circuit Breaker States
1.CLOSED: Requests are allowed normally.
2.OPEN: Requests are blocked temporarily after repeated failures.
3.HALF-OPEN: A test request is allowed to check whether the service has recovered.

Implementation
** Set the failure limit to 3.
** Simulate a payment service failure.
** Count consecutive failures.
** Open the circuit after 3 failures.
** Block further requests while the circuit is OPEN.
** Wait for the recovery timeout before testing the service again.

Real-World Applications
** Online payment systems
** E-commerce applications
** Microservices architecture
** External API integrations
** Cloud -based applications

Key Learning
Learned how the Circuit Breaker Pattern prevents repeated requests to unavailable services and helps improve application reliability.