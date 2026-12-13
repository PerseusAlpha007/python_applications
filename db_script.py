import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah"
)

mycursor=conn.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS Fashion_Frenzy")
#create table query

supplier='''
    CREATE TABLE IF NOT EXISTS supplier_info(
    supplier_id INT PRIMARY KEY AUTO_INCREMENT,
    supplier_name VARCHAR(50) NOT NULL,
    supplier_gstin VARCHAR(15) NOT NULL,
    supplier_contact INT NOT NULL
    supplier_Email VARCHAR(50) NOT NULL,
    transport_name VRACHAR(50)
    )AUTO_INCREMENT=5000;
'''

products='''
    CREATE TABLE IF NOT EXISTS ff_product_info(
    product_id PRIMARY KEY AUTO_INCREMRNT,
    product_name VARCHAR(50) NOT NULL,
    product_category VARCHAR(50) NOT NULL
    price DECIMAL(15.2) NOT NULL
    )AUTO_INCREMRENT=10000;
'''


