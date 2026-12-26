Case 23 - Webhook Handling and Signature Verification

Overview
Webhook handling allows applications to receive automatic notifications from external services when an event occurs.
Signature Verification helps verify whether a webhook notification is authentic and has not been modified.
In this case study, we simulate a payment gateway webhook using Python's hmac and hashlib modules.

Real-World Scenario
Imagine a customer makes an online payment.
The payment gateway sends a webhook notification to the application indicating whether the payment was successful.

The application verifies the webhook signature before accepting the notification.

Concepts Covered

** Webhooks
** HMAC
** SHA-256 Hashing
** Signature Generation
** signature Verification
** Message Integrity
** Secure Signature Comparison

Technologies Used
** python
** hmac module
** hashlib module

How it Works
1. Define a secret key shared by the payment gateway and application.
2. Create a payment notification message.
3. Generate an HMAC signature using SHA-256.
4. Receive the signature.
5. Generate the expected signature again.
6. Compare both signatures using hmac.compare_digest().
7. Accept valid notifications and reject invalid ones.
