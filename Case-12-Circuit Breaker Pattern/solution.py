import time
class CircuitBreaker:
    def __init__(self,failure_limit=3,recovery_time=5):
        self.failure_limit=failure_limit
        self.recovery_time=recovery_time
        self.failure_count=0
        self.state="CLOSED"
        self.last_failure_time=0
    def call_service(self,service):
        if self.state=="OPEN":
            if time.time()-self.last_failure_time>=self.recovery_time:
                self.state="HALF-OPEN"
                print("Circuit is HALF-OPEN. Testing service...")
            else:
                print("Request blocked! Circuit is open.")
                return
        try:
            result=service()
            print("Service response:", result)
            self.failure_count=0
            self.state="CLOSED"
        except Exception as error:
            self.failure_count+=1
            self.last_failure_time=time.time()
            print("Service failed:",error)
            if self.failure_count>=self.failure_limit:
                self.state="OPEN"
                print("Circuit is OPEN. Requests temporarily blocked.")
def payment_service():
    raise Exception("Payment service unavailable")
breaker=CircuitBreaker()
for i in range(5):
    print("\nRequest",i+1)
    breaker.call_service(payment_service)
    time.sleep(1)
