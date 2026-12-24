import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah"
)
mycursor=conn.cursor()

# cdb='''
#     CREATE DATABASE IF NOT EXISTS fashion_frenzy
# '''
# mycursor.execute(cdb)

supplier='''
    CREATE TABLE IF NOT EXISTS supplier_info(
    supplier_id INT PRIMARY KEY AUTO_INCREMENT,
    supplier_name VARCHAR(50) NOT NULL,
    supplier_gstin VARCHAR(15) NOT NULL,
    supplier_contact INT NOT NULL
    )AUTO_INCREMENT=5000;
'''


products='''
    CREATE TABLE IF NOT EXISTS product_info(
    product_id PRIMARY KEY AUTO_INCREMRNT,
    product_name VARCHAR(50) NOT NULL,
    price DECIMAL(15.2) NOT NULL
    )AUTO_INCREMRENT=10000;
'''

purchase='''
    CREATE TABLE IF NOT EXISTS purchase_info(
    purchase_id PRIMARY KEY AUTO_INCREMENT,
    supplier_id INt,
    product_id INT,
    purchase_QTY DECIMAL(20,2) NOT NULL,
    purchase_time TIMESTAMP DEFAULT CURRENT TIMESTAMP,
    FOREIGN KEY (supplier_id) REFERENCES supplier_info(supplier_id),
    FOREIGN KEY (product_id) REFERENCES product_info(product_id)
    )AUTO_INCREMENT=20000;
'''

stock='''
    CREATE TABLE IF NOT EXISTS stock_info(
    stock_id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT,
    supplier_id INt,
    current_stock DECIMAL(20,2) NOT NULL,
    FOREIGN KEY (product_id) REFERENCES product_info(product_id),
    FOREIGN KEY (supplier_id) REFERENCES supplier_info(supplier_id)
    )AUTO_INCREMENT=30000;
'''

customer='''
    CREATE TABLE IF NOT EXISTS customer_info(
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCAHR(50) NOT NULL,
    city VARCAHAR(30) NOT NULL,
    bill DECIMAL(20,2) NOT NULL
    )AUTO_INCREMRNT=40000;
'''

sales='''
    CREATE TABLE IF NOT EXISTS sales_info(
    sales_id PRIMARY KEY AUTO_ICREMENT,
    product_id INT,
    customer_id INT,
    sale_qty,
    sale_date TIMESTAMP DEFAULT CURRENT TIMESTAMP
    )
'''