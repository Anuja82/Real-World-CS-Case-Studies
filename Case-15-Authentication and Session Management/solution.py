import uuid
users={
    "anuja": "python123",
    "admin": "admin123"
}
sessions={}
def login(username, password):
    if username in users and users[username]==password:
        session_id=str(uuid.uuid4())
        sessions[session_id]=username
        print("Login successful!")
        print("Session ID:",session_id)
        return session_id
    else:
        print("Invalid username or password.")
        return None
def access_dashboard(session_id):
    if session_id in sessions:
        print("Welcome",sessions[session_id])
        print("Dashboard accessed successfully.")
    else:
        print("Access denied! Please login.")
def logout(session_id):
    if session_id in sessions:
        del sessions[session_id]
        print("Logout successful!")
    else:
        print("Session not found.")
session=login("anuja","python123")
if session:
    access_dashboard(session)
    logout(session)
    access_dashboard(session)
        