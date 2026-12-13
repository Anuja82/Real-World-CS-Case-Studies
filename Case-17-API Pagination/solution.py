products=[
    "Laptop",
    "Mobile",
    "Headphones",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Printer",
    "Tablet",
    "Webcam",
    "Speaker"
]
def get_products(page,page_size):
    start=(page-1)*page_size
    end=start+page_size
    result=products[start:end]
    return result
page_size=3
total_products=len(products)
total_pages=(total_products+page_size-1)//page_size
for page in range(1,total_pages+1):
    print("\nPage",page)
    result=get_products(page,page_size)
    for product in result:
        print(product)