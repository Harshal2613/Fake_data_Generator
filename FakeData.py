from fastapi import FastAPI
from faker import Faker
import random
from datetime import datetime, timedelta

app = FastAPI()
fake = Faker()

@app.get("/generate")
def generate_fake_data(count: int = 10):
    def generate_order():
        categories = ["Electronics", "Clothing", "Home & Kitchen", "Sports", "Books"]
        category = random.choice(categories)
        product_name = random.choice(["Phone", "Laptop", "Headphones", "Smartwatch", "Shoes", "Mixer"])
        quantity = random.randint(1, 10)
        price = round(random.uniform(10, 500), 2)
        discount_rate = random.choice([0, 0.05, 0.1, 0.15, 0.2])
        discount = round(price * discount_rate, 2)
        sales = round((price - discount) * quantity, 2)
        return {
            "DateOrders": datetime.now().strftime("%Y-%m-%d"),
            "Product Name": product_name,
            "Category Name": category,
            "Product Price": price,
            "Order Item Discount": discount,
            "Order Item Discount Rate": discount_rate,
            "Order Item Quantity": quantity,
            "Sales": sales,
            "Order City": fake.city(),
            "Order State": fake.state(),
            "Order Region": random.choice(["North", "South", "East", "West"]),
            "Order Country": fake.country()
        }

    return [generate_order() for _ in range(count)]
