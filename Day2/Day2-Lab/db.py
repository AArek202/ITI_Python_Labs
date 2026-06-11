#! /usr/bin/env python3

# used xampp for mysql connection, here is the queries used to make the DB and the table:

# CREATE DATABASE company_db;
# USE company_db;
# CREATE TABLE employee (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     first_name VARCHAR(50),
#     last_name VARCHAR(50),
#     age INT,
#     department VARCHAR(50),
#     salary DOUBLE,
#     role VARCHAR(20),
#     managed_department VARCHAR(50)
# );

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="company_db"
)

cursor = conn.cursor()