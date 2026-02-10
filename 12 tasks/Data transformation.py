# "2. Data Transformation :                                                                                                                                                                                Add a new column to categorize customers based on their spending (High, Medium, Low).
# Calculate the total number of products sold per category.
# Create a pivot table showing the revenue generated per product category per month."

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

products = pd.DataFrame({
    'product_id': [1,2,3,4,5,6,7,8,9,10],
    'product_name': ['Laptop','Smartphone','Tablet','Monitor','Keyboard','Mouse','Headphones','Webcam','Printer','Smartwatch'],
    'price': [1000,500,300,200,50,30,80,60,150,250],
    'stock_quantity': [50,100,75,80,60,120,150,90,40,35],
    'category': ['Electronics','Electronics','Electronics','Electronics','Accessories',
                 'Accessories','Accessories','Accessories','Accessories','Electronics']
})

orders = pd.DataFrame({
    'order_id': [1,2,3,4,5,6,7,8,9,10],
    'customer_id': [1,2,3,4,5,6,7,8,9,10],
    'order_date': ['15-02-2023','10/3/2023','25-04-2023','12/6/2023','20-07-2023','10/5/2023',
                   '14-08-2023','1/2/2023','23-09-2023','11/11/2023'],
    'total_amount': [2000,1400,2400,500,550,110,420,1250,1900,300]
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
# Step 2: Add Spending Category
# -----------------------
# Total spending per customer
customer_spending = order_items.merge(orders[['order_id','customer_id']], on='order_id') \
                              .groupby('customer_id')['item_price'].sum().reset_index()

# Define spending category
def categorize_spending(amount):
    if amount >= 2000:
        return 'High'
    elif amount >= 1000:
        return 'Medium'
    else:
        return 'Low'

customer_spending['spending_category'] = customer_spending['item_price'].apply(categorize_spending)

# Merge back to customers
customers = customers.merge(customer_spending[['customer_id','spending_category']], on='customer_id')
print("Customers with Spending Category:")
print(customers[['customer_id','first_name','spending_category']], "\n")

# -----------------------
# Step 3: Total number of products sold per category
# -----------------------
order_items_with_products = order_items.merge(products[['product_id','category']], on='product_id')
products_sold_category = order_items_with_products.groupby('category')['quantity'].sum().reset_index()
print("Total Products Sold per Category:")
print(products_sold_category, "\n")

# -----------------------
# Step 4: Pivot Table: Revenue per Product Category per Month
# -----------------------
# Merge order_items → orders → products to get category and order month
order_items_with_details = order_items.merge(orders[['order_id','order_date']], on='order_id') \
                                      .merge(products[['product_id','category']], on='product_id')

order_items_with_details['month'] = order_items_with_details['order_date'].dt.to_period('M')
pivot_table = order_items_with_details.pivot_table(
    values='item_price',
    index='month',
    columns='category',
    aggfunc='sum',
    fill_value=0
).reset_index()

print("Pivot Table: Revenue per Product Category per Month:")
print(pivot_table)
