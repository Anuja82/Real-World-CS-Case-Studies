class Cache:
    def __init__(self):
        self.cache={}
    def get_product(self,product_id):
        if product_id in self.cache:
            print("Cache Hit! Getting data from cache.")
            return self.cache[product_id]
        else:
            print("Cache Miss! Fetching data from database.")
            product=self.fetch_from_database(product_id)
            self.cache[product_id]=product
            return product
    def fetch_from_database(self,product_id):
        database={
            101:"Laptop",
            102:"Mobile",
            103:"Headphones"
        }
        return database.get(product_id,"Product not found")
cache=Cache()
for i in range(3):
    print("\nRequests",i+1)
    product=cache.get_product(101)
    print("Product:",product)