Case 15 - Authentication and Session Management

Problem Statement
Web applications need to verify user identities before allowing access to protected resources.

When a user logs in successfully, the application creates a session to maintain the user's authenticated state.

When the user logs out, the session is destroyed to prevent further access.

Objective
To implement a simple authentication and session management system using Python.

Concepts Used
** Python Functions
** Dictionaries
** Conditional Statements
** User Authentication
** Session Management
** UUID (Universally Unique Identifier)
** Login and Logout

How It Works
1. create a simulated user database containing usernames and passwords.
2. Accept login credentials.
3. Verify the username and password.
4. Generate a unique session ID using UUID.
5. Store the session ID and username in a dictionary.
6. Allow dashboard access if the session is valid.
7. Delete the session when the user logs out.

Authentication Flow
1. User Login
2. Credential Verification
3. Session Creation
4. Dashboard Access
5. User Logout
6. Session Destruction

Expected Behaviour
** Valid credentials allow successful login.
** A unique session ID is generated.
** Authenticated users can access the dashboard.
** Logout removes the active session.
** Access after logout is denied.

Real-World Applications
** E-commerce Website
** Banking applications
** Social media platforms
** Online portals
** Web-based management systems

Security Note
This project is an educational simulation. Real-world applications should use password hashing, secure session storage, HTTPS, and appropriate session security protections.

Key Learning
Learned how user authentication works and how sessions are created, maintained, and destroyed during login and logout.

Technology 
Python
