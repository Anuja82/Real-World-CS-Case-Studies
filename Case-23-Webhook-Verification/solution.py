import hmac
import hashlib

SECRET_KEY=b"my_secret_key"
payment_data=b"payment_id=101&status=success"
def generate_signature(data):
    signature=hmac.new(SECRET_KEY,data,hashlib.sha256).hexdigest()
    return signature
def verify_signature(data,received_signature):
    expected_signature=generate_signature(data)
    return hmac.compare_digest(expected_signature,received_signature)
signature=generate_signature(payment_data)
print("Generated Signature:",signature)
if verify_signature(payment_data,signature):
    print("Webhook Verified! Payment Accepted.")
else:
    print("Invalid Webhook! Payment Rejected.")
fake_signature="invalid_signature"
if verify_signature(payment_data,fake_signature):
    print("Webhook Verified! Payment Accepted.")
else:
    print("Invalid Webhook! Payment Rejected.")