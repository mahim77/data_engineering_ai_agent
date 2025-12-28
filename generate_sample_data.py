# Sample Data Generator for Testing the Data Engineering Agent
# This script creates sample datasets to test the agent's capabilities

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Create output directory
import os
os.makedirs('sample_data', exist_ok=True)

print("Generating sample datasets...")

# 1. Customers Dataset
num_customers = 1000
customers = pd.DataFrame({
    'customer_id': range(1, num_customers + 1),
    'first_name': [f'FirstName{i}' for i in range(1, num_customers + 1)],
    'last_name': [f'LastName{i}' for i in range(1, num_customers + 1)],
    'email': [f'customer{i}@example.com' for i in range(1, num_customers + 1)],
    'phone': [f'+1-555-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}' for _ in range(num_customers)],
    'registration_date': [datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1400)) for _ in range(num_customers)],
    'country': np.random.choice(['USA', 'Canada', 'UK', 'Germany', 'France'], num_customers),
    'loyalty_status': np.random.choice(['Bronze', 'Silver', 'Gold', 'Platinum'], num_customers, p=[0.4, 0.3, 0.2, 0.1]),
    'lifetime_value': np.random.exponential(500, num_customers).round(2)
})

# Add some nulls for quality testing
customers.loc[random.sample(range(num_customers), 50), 'phone'] = None
customers.loc[random.sample(range(num_customers), 30), 'country'] = None

customers.to_csv('sample_data/customers.csv', index=False)
print(f"✓ Created customers.csv ({len(customers)} rows)")

# 2. Products Dataset
num_products = 200
products = pd.DataFrame({
    'product_id': range(1, num_products + 1),
    'product_name': [f'Product {i}' for i in range(1, num_products + 1)],
    'category': np.random.choice(['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books'], num_products),
    'price': np.random.uniform(10, 1000, num_products).round(2),
    'cost': lambda x: x * 0.6,  # Will be calculated
    'stock_quantity': np.random.randint(0, 500, num_products),
    'supplier_id': np.random.randint(1, 21, num_products),
    'launch_date': [datetime(2018, 1, 1) + timedelta(days=random.randint(0, 2000)) for _ in range(num_products)],
    'is_active': np.random.choice([True, False], num_products, p=[0.85, 0.15])
})

# Calculate cost based on price
products['cost'] = (products['price'] * 0.6).round(2)

# Add some quality issues
products.loc[random.sample(range(num_products), 20), 'supplier_id'] = None

products.to_csv('sample_data/products.csv', index=False)
print(f"✓ Created products.csv ({len(products)} rows)")

# 3. Orders Dataset (references customers)
num_orders = 3000
orders = pd.DataFrame({
    'order_id': range(1, num_orders + 1),
    'customer_id': np.random.randint(1, num_customers + 1, num_orders),
    'order_date': [datetime(2021, 1, 1) + timedelta(days=random.randint(0, 1400)) for _ in range(num_orders)],
    'order_status': np.random.choice(['Pending', 'Processing', 'Shipped', 'Delivered', 'Cancelled'], 
                                    num_orders, p=[0.1, 0.15, 0.25, 0.45, 0.05]),
    'total_amount': np.random.uniform(20, 2000, num_orders).round(2),
    'shipping_address': [f'{random.randint(1, 9999)} Main St, City{random.randint(1, 100)}' for _ in range(num_orders)],
    'payment_method': np.random.choice(['Credit Card', 'PayPal', 'Bank Transfer', 'Cash'], num_orders, p=[0.5, 0.3, 0.15, 0.05])
})

# Add duplicates for testing
orders = pd.concat([orders, orders.sample(10)], ignore_index=True)

orders.to_csv('sample_data/orders.csv', index=False)
print(f"✓ Created orders.csv ({len(orders)} rows)")

# 4. Order Items Dataset (references orders and products)
num_order_items = 5000
order_items = pd.DataFrame({
    'order_item_id': range(1, num_order_items + 1),
    'order_id': np.random.randint(1, num_orders + 1, num_order_items),
    'product_id': np.random.randint(1, num_products + 1, num_order_items),
    'quantity': np.random.randint(1, 10, num_order_items),
    'unit_price': np.random.uniform(10, 1000, num_order_items).round(2),
    'discount_percentage': np.random.choice([0, 5, 10, 15, 20], num_order_items, p=[0.5, 0.2, 0.15, 0.1, 0.05])
})

order_items['line_total'] = (order_items['quantity'] * order_items['unit_price'] * 
                              (1 - order_items['discount_percentage'] / 100)).round(2)

order_items.to_csv('sample_data/order_items.csv', index=False)
print(f"✓ Created order_items.csv ({len(order_items)} rows)")

# 5. Suppliers Dataset (referenced by products)
num_suppliers = 20
suppliers = pd.DataFrame({
    'supplier_id': range(1, num_suppliers + 1),
    'supplier_name': [f'Supplier {i} Ltd.' for i in range(1, num_suppliers + 1)],
    'contact_person': [f'Contact Person {i}' for i in range(1, num_suppliers + 1)],
    'email': [f'supplier{i}@suppliers.com' for i in range(1, num_suppliers + 1)],
    'country': np.random.choice(['USA', 'China', 'Germany', 'Japan', 'India'], num_suppliers),
    'rating': np.random.uniform(3.0, 5.0, num_suppliers).round(1),
    'contract_start_date': [datetime(2015, 1, 1) + timedelta(days=random.randint(0, 2000)) for _ in range(num_suppliers)]
})

suppliers.to_csv('sample_data/suppliers.csv', index=False)
print(f"✓ Created suppliers.csv ({len(suppliers)} rows)")

# 6. Employee Dataset (for HR analytics example)
num_employees = 500
employees = pd.DataFrame({
    'employee_id': range(1, num_employees + 1),
    'full_name': [f'Employee {i}' for i in range(1, num_employees + 1)],
    'department': np.random.choice(['Sales', 'Marketing', 'Engineering', 'HR', 'Finance', 'Operations'], 
                                   num_employees, p=[0.25, 0.15, 0.25, 0.1, 0.15, 0.1]),
    'job_title': np.random.choice(['Manager', 'Senior', 'Junior', 'Lead', 'Specialist'], num_employees),
    'hire_date': [datetime(2015, 1, 1) + timedelta(days=random.randint(0, 3000)) for _ in range(num_employees)],
    'salary': np.random.uniform(40000, 150000, num_employees).round(2),
    'manager_id': [random.randint(1, num_employees) if random.random() > 0.3 else None for _ in range(num_employees)],
    'office_location': np.random.choice(['New York', 'London', 'Tokyo', 'Berlin', 'Remote'], num_employees),
    'employment_type': np.random.choice(['Full-time', 'Part-time', 'Contract'], num_employees, p=[0.8, 0.1, 0.1])
})

employees.to_csv('sample_data/employees.csv', index=False)
print(f"✓ Created employees.csv ({len(employees)} rows)")

print("\n" + "="*50)
print("Sample data generation complete!")
print("="*50)
print("\nGenerated files in 'sample_data/' directory:")
print("  - customers.csv (1000 rows)")
print("  - products.csv (200 rows)")
print("  - orders.csv (3010 rows)")
print("  - order_items.csv (5000 rows)")
print("  - suppliers.csv (20 rows)")
print("  - employees.csv (500 rows)")
print("\nYou can now use these files to test the Data Engineering Agent!")
