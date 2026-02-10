import pandas as pd

# -----------------------
# Step 1: DataFrames (same as before)
# -----------------------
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

orders = pd.DataFrame({
    'order_id': [1,2,3,4,5,6,7,8,9,10],
    'customer_id': [1,2,3,4,5,6,7,8,9,10],
    'order_date': ['15-02-2023','10/3/2023','25-04-2023','12/6/2023','20-07-2023','10/5/2023',
                   '14-08-2023','1/2/2023','23-09-2023','11/11/2023'],
    'total_amount': [2000,1400,2400,500,550,110,420,1250,1900,300]
})

products = pd.DataFrame({
    'product_id': [1,2,3,4,5,6,7,8,9,10],
    'product_name': ['Laptop','Smartphone','Tablet','Monitor','Keyboard','Mouse','Headphones','Webcam','Printer','Smartwatch'],
    'price': [1000,500,300,200,50,30,80,60,150,250],
    'stock_quantity': [50,100,75,80,60,120,150,90,40,35]
})

order_items = pd.DataFrame({
    'order_item_id': list(range(1,21)),
    'order_id': [1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10],
    'product_id': [1,2,2,3,1,4,3,5,4,5,6,7,8,9,10,1,2,3,4,5],
    'quantity': [1,2,1,3,2,2,1,4,2,3,1,1,2,2,1,1,2,3,1,2],
    'item_price': [1000,500,500,300,1000,200,300,50,200,50,30,80,60,150,250,1000,500,300,200,50]
})

# Convert order_date to datetime
orders['order_date'] = pd.to_datetime(orders['order_date'], dayfirst=True, errors='coerce')

# -----------------------
# 1. Merge orders and customers to get number of orders per city
# -----------------------
orders_with_customers = orders.merge(customers, on='customer_id', how='left')
orders_per_city = orders_with_customers.groupby('City')['order_id'].count().reset_index()
orders_per_city.rename(columns={'order_id':'num_orders'}, inplace=True)
print("Number of Orders per City:")
print(orders_per_city, "\n")

# -----------------------
# 2. Filter out customers who haven’t placed any orders
# -----------------------
customers_with_orders = customers[customers['customer_id'].isin(orders['customer_id'])]
print("Customers Who Placed Orders:")
print(customers_with_orders[['customer_id','first_name','City']], "\n")

# -----------------------
# 3. Join order_items with products to calculate total revenue per product
# -----------------------
order_items_with_products = order_items.merge(products[['product_id','product_name']], on='product_id')
revenue_per_product = order_items_with_products.groupby('product_name')['item_price'].sum().reset_index()
revenue_per_product.rename(columns={'item_price':'total_revenue'}, inplace=True)
print("Total Revenue per Product:")
print(revenue_per_product)
