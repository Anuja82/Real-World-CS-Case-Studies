import time
cache={}
def set_cache(key, value, ttl):
    expiry_time=time.time()+ttl
    cache[key]={
        "value":value,
        "expiry":expiry_time
    }
    print("Data stored in cache:", key)
def get_cache(key):
    if key not in cache:
        print("Data not found in cache!")
        return
    current_time=time.time()
    if current_time<cache[key]["expiry"]:
        print("Cache HIT:",cache[key]["value"])
    else:
        print("Cache EXPIRED!")
        del cache[key]
set_cache("Product","Laptop - Rs.50000",5)
get_cache("Product")
print("\nWaiting for 6 seconds...")
time.sleep(6)
get_cache("product")