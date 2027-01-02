import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="Fashion_Frenzy1"
)

mycursor=conn.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS Fashion_Frenzy1")
#create table query

supplier='''
    CREATE TABLE IF NOT EXISTS ff1_supplier_info(
    supplier_id INT PRIMARY KEY AUTO_INCREMENT,
    supplier_name VARCHAR(50) NOT NULL,
    supplier_gstin VARCHAR(15) NOT NULL,
    supplier_contact VARCHAR(50) NOT NULL,
    supplier_Email VARCHAR(50) NOT NULL,
    transport_name VARCHAR(50)
    )AUTO_INCREMENT=5000;
'''
# mycursor.execute(supplier)
# for i in mycursor:
#     print(i)
# mycursor.execute("DESCRIBE ff1_supplier_info")
# for i in mycursor.fetchall():
#     print(i)
iq1='''
    INSERT INTO ff1_supplier_info(supplier_name,supplier_gstin,supplier_contact,supplier_Email,transport_name)
    VALUES(%s,%s,%s,%s,%s)
'''
s=("Zara","WE78TR65SA12GH7","8789456532","zara123@gmail.com","TATA Logistics")

# mycursor.execute(iq1,s)  
conn.commit()
# mycursor.execute("SELECT * FROM ff1_supplier_info")
# for i in mycursor.fetchall():
#     print(i)

# rows=mycursor.fetchall()
# print(len(rows))
# # for row in rows:

# mycursor.execute("SHOW TABLES")
# for i in mycursor.fetchall():
#     print(i)



products='''
    CREATE TABLE IF NOT EXISTS ff1_product_info(
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(50) NOT NULL,
    product_category VARCHAR(50) NOT NULL,
    product_discription VARCHAR(50) NOT NULL,
    price DECIMAL(15,2) NOT NULL
    )AUTO_INCREMENT=10000;
'''
# mycursor.execute(products)
# mycursor.execute("DESCRIBE ff1_product_info")
# for i in mycursor.fetchall():
#     print(i)

iq2='''
    INSERT INTO ff1_product_info(product_name,product_category,product_description,price)
    VALUES(%s,%s,%s,%s)
'''
p1=("Zara Z1975 Cropped Denim Jacket", "Outerwear", "Cropped denim jacket with buttoned front and chest patch pockets", 2550.00)
p2=("Zara Mini Shirt Dress", "Dresses", "Collared mini shirt dress with long sleeves and front button fastening", 4350.00)
# mycursor.execute(iq2,p2)
# conn.commit()

alq1='''
    ALTER TABLE ff1_product_info CHANGE COLUMN product_discription product_description VARCHAR(225) NOT NULL 
'''
alq2='''
    ALTER TABLE ff1_product_info MODIFY COLUMN product_name VARCHAR(100) NOT NULL
'''
# mycursor.execute(alq2)
# mycursor.execute("DESCRIBE ff1_product_info")
# for i in mycursor.fetchall():
#     print(i)

# mycursor.execute("SELECT * FROM ff1_product_info")
# for i in mycursor.fetchall():
#     print(i)


customer = '''
    CREATE TABLE IF NOT EXISTS ff1_customer_info(
        customer_id INT PRIMARY KEY AUTO_INCREMENT,
        customer_name VARCHAR(50) NOT NULL,
        gender VARCHAR(20) CHECK (gender IN ('Male','Female','Prefer not to say')),
        customer_contact VARCHAR(15),
        customer_city VARCHAR(50) NOT NULL
    ) AUTO_INCREMENT=20000;
'''

# mycursor.execute(customer)
# mycursor.execute("DESCRIBE ff1_customer_info")
# for c in mycursor.fetchall():
#     print(c)

iq3='''
    INSERT INTO ff1_customer_info(customer_name,gender,customer_contact,customer_city)
    VALUES(%s,%s,%s,%s)
'''
c1=('Aarav Sharma', 'Male', '9876543210', 'Mumbai')
# mycursor.executemany(iq3,c1)
conn.commit()
# mycursor.execute("SELECT * FROM ff1_customer_info")
# for c in mycursor.fetchall():
#     print(c)

purchase_order='''
    CREATE TABLE IF NOT EXISTS ff1_purchase_order_info(
    purchase_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(150) NOT NULL,
    product_price DECIMAL(15,2) NOT NULL,
    purchase_qty INT,
    supplier_name VARCHAR(100),
    total_ammount DECIMAL(15, 2) GENERATED ALWAYS AS (product_price * purchase_qty) STORED,
    purchase_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )AUTO_INCREMENT=30000;
'''
# mycursor.execute(purchase_order)
# mycursor.execute("DESCRIBE ff1_purchase_order_info")
# for o in mycursor.fetchall():
#     print(o)

iq4 = (
    '''
        INSERT INTO ff1_purchase_order_info(product_name,product_price,purchase_qty,supplier_name)
        VALUES(%s,%s,%s,%s)
'''
)
o = [('Zara Slim Fit Cotton Shirt', 2990.00, 15, 'TATA Logistics'),
    ('United Colors of Benetton Polo T-Shirt', 1799.00, 25, 'Delhivery B2B'),
    ('Levi''s 511 Slim Fit Jeans', 3599.00, 20, 'Gati KWE'),
    ('Allen Solly Formal Trousers', 2499.00, 18, 'Safexpress')]

# mycursor.executemany(iq4,o)
# conn.commit()
# mycursor.execute("SELECT * FROM ff1_purchase_order_info")
# for o in mycursor.fetchall():
#     print(o)

