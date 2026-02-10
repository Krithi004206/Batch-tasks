# "Tables are given in the table details sheet(Customers, Products, Orders& Order_items for the below 3               1. Data Analysis & Aggregation :                                                                                                                                                             Find the total revenue per city.
# Find the most frequently purchased product.
# Get the top 5 customers who have spent the most.
# Find all orders with more than 3 items purchased."
import pandas as pd

# -----------------------
# Step 1: Create DataFrames
# -----------------------

# Customers
customers = pd.DataFrame({
    'customer_id': [1,2,3,4,5,6,7,8,9,10],
    'first_name': ['John','Jane','Alice','Bob','Charlie','David','Emma','Frank','Grace','Hank'],
    'last_name': ['Doe','Smith','Johnson','Brown','Davis','Wilson','Taylor','Clark','Hall','White'],
    'email': ['john.doe@example.com','jane.smith@example.com','alice.johnson@example.com',
              'bob.brown@example.com','charlie.davis@example.com','david.wilson@example.com',
              'emma.taylor@example.com','frank.clark@example.com','grace.hall@example.com','hank.white@example.com'],
    'phone': ['123-456-7890','234-567-8901','345-678-9012','456-789-0123','567-890-1234',
              '678-901-2345','789-012-3456','890-123-4567','901-234-5678','012-345-6789'],
    'City': ['New York','Los Angeles','Chicago','Houston','Seattle','Miami','Boston','Denver','Dallas','San Francisco']
})

# Products
products = pd.DataFrame({
    'product_id': [1,2,3,4,5,6,7,8,9,10],
    'product_name': ['Laptop','Smartphone','Tablet','Monitor','Keyboard','Mouse','Headphones','Webcam','Printer','Smartwatch'],
    'price': [1000,500,300,200,50,30,80,60,150,250],
    'stock_quantity': [50,100,75,80,60,120,150,90,40,35]
})

# Orders
orders = pd.DataFrame({
    'order_id': [1,2,3,4,5,6,7,8,9,10],
    'customer_id': [1,2,3,4,5,6,7,8,9,10],
    'order_date': ['15-02-2023','10/3/2023','25-04-2023','12/6/2023','20-07-2023','10/5/2023',
                   '14-08-2023','1/2/2023','23-09-2023','11/11/2023'],
    'total_amount': [2000,1400,2400,500,550,110,420,1250,1900,300]
})

# Order Items
order_items = pd.DataFrame({
    'order_item_id': list(range(1,21)),
    'order_id': [1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10],
    'product_id': [1,2,2,3,1,4,3,5,4,5,6,7,8,9,10,1,2,3,4,5],
    'quantity': [1,2,1,3,2,2,1,4,2,3,1,1,2,2,1,1,2,3,1,2],
    'item_price': [1000,500,500,300,1000,200,300,50,200,50,30,80,60,150,250,1000,500,300,200,50]
})

# -----------------------
# Step 2: Total revenue per city
# -----------------------
revenue_city = order_items.merge(orders[['order_id','customer_id']], on='order_id') \
                          .merge(customers[['customer_id','City']], on='customer_id')
revenue_per_city = revenue_city.groupby('City')['item_price'].sum().reset_index()
print("Total Revenue per City:")
print(revenue_per_city, "\n")

# -----------------------
# Step 3: Most frequently purchased product
# -----------------------
product_freq = order_items.groupby('product_id')['quantity'].sum().reset_index()
most_frequent_product_id = product_freq.sort_values('quantity', ascending=False).iloc[0]['product_id']
most_frequent_product_name = products.loc[products['product_id']==most_frequent_product_id, 'product_name'].values[0]
print("Most Frequently Purchased Product:", most_frequent_product_name, "\n")

# -----------------------
# Step 4: Top 5 customers by spending
# -----------------------
customer_spending = order_items.merge(orders[['order_id','customer_id']], on='order_id') \
                              .groupby('customer_id')['item_price'].sum().reset_index()
top5_customers = customer_spending.merge(customers, on='customer_id') \
                                  .sort_values('item_price', ascending=False).head(5)
print("Top 5 Customers by Spending:")
print(top5_customers[['customer_id','first_name','last_name','item_price']], "\n")

# -----------------------
# Step 5: Orders with more than 3 items
# -----------------------
order_item_count = order_items.groupby('order_id')['quantity'].sum().reset_index()
orders_gt3_items = order_item_count[order_item_count['quantity'] > 3]
print("Orders with More Than 3 Items:")
print(orders_gt3_items)



