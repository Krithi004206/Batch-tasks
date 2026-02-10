import pandas as pd
customers = pd.DataFrame({
    "customer_id": [1,2,3,4,5,6,7,8,9,10],
    "first_name": ["John","Jane","Alice","Bob","Charlie","David","Emma","Frank","Grace","Hank"],
    "last_name": ["Doe","Smith","Johnson","Brown","Davis","Wilson","Taylor","Clark","Hall","White"],
    "email": [
        "john.doe@example.com","jane.smith@example.com","alice.johnson@example.com",
        "bob.brown@example.com","charlie.davis@example.com","david.wilson@example.com",
        "emma.taylor@example.com","frank.clark@example.com","grace.hall@example.com",
        "hank.white@example.com"
    ],
    "phone": [
        "123-456-7890","234-567-8901","345-678-9012","456-789-0123","567-890-1234",
        "678-901-2345","789-012-3456","890-123-4567","901-234-5678","012-345-6789"
    ],
    "city": ["New York","Los Angeles","Chicago","Houston","Seattle","Miami","Boston","Denver","Dallas","San Francisco"]
})
orders = pd.DataFrame({
    "order_id": list(range(1, 11)),
    "customer_id": list(range(1, 11))
})
products = pd.DataFrame({
    "product_id": [1,2,3,4,5,6,7,8,9,10],
    "product_name": [
        "Laptop","Smartphone","Tablet","Monitor","Keyboard",
        "Mouse","Headphones","Webcam","Printer","Smartwatch"
    ],
    "price": [1000,500,300,200,50,30,80,60,150,250],
    "stock_quantity": [50,100,75,80,60,120,150,90,40,35]
})
order_items = pd.DataFrame({
    "order_item_id": range(1, 21),
    "order_id": [1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10],
    "product_id": [1,2,2,3,1,4,3,5,4,5,6,7,8,9,10,1,2,3,4,5],
    "quantity": [1,2,1,3,2,2,1,4,2,3,1,1,2,2,1,1,2,3,1,2],
    "item_price": [1000,500,500,300,1000,200,300,50,200,50,30,80,60,150,250,1000,500,300,200,50]
})

# Number of Orders From Each City
orders_customers = orders.merge(customers, on="customer_id", how="inner")

orders_per_city = (
    orders_customers
    .groupby("city")
    .agg(order_count=("order_id", "count"))
    .reset_index()
)

print("Orders per City:")
print(orders_per_city)

# Filter Customers Who Have Placed Orders
customers_with_orders = customers.merge(
    orders[["customer_id"]],
    on="customer_id",
    how="inner"
)

print("\nCustomers with Orders:")
print(customers_with_orders[["customer_id", "first_name", "city"]])

# Total Revenue Per Product
order_items_products = order_items.merge(products, on="product_id", how="inner")

order_items_products["revenue"] = (
    order_items_products["quantity"] * order_items_products["item_price"]
)

revenue_per_product = (
    order_items_products
    .groupby("product_name")
    .agg(total_revenue=("revenue", "sum"))
    .reset_index()
)

print("\nTotal Revenue per Product:")
print(revenue_per_product)

