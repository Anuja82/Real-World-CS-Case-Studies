valid_api_keys=[
    "ABC123",
    "XYZ789",
    "KEY456"
]
def authenticate_api(api_key):
    if api_key in valid_api_keys:
        print("Authentication Successful!")
        print("Access Granted.")
        print("Access Denied.")
print("Test 1:")
authenticate_api("ABC123")
print()
print("Test 2:")
authenticate_api("INVALID123")