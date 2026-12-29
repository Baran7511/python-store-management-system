Python Store Management System

A console-based store management system developed using Python, Object-Oriented Programming, MySQL, and MongoDB.

Project Overview

This project is a role-based store management application that allows customers, sellers, and administrators to interact with a store through a command-line interface.

It combines relational and NoSQL databases to manage store operations and product reviews.

Features

Customer

- User registration and login
- Browse and search products
- Manage shopping cart
- Purchase products
- View purchase history
- Add product comments and ratings
- View product comments

Seller

- Add new products
- Delete products
- Edit existing products

Administrator

- Review and manage product approval
- Review administrator accounts

Comment System

- Customers can comment only on products they have purchased.
- Each customer can submit one comment per product.
- Product ratings range from 1 to 5.
- Comments and ratings are stored in MongoDB.

Technologies Used

- Python
- Object-Oriented Programming (OOP)
- MySQL
- MongoDB
- mysql-connector-python
- PyMongo
- Colorama

Database Architecture

MySQL: Used for managing the main store data, including users, products, shopping carts, and purchases.

MongoDB: Used for storing product comments and ratings.

Project Structure

python-store-management-system/
│
├── main.py
├── functions.py
├── oop.py
├── database.py
├── database_funcs.py
├── comments.py
├── mongo_test.py
├── requirements.txt
└── .gitignore

Installation and Usage

1. Clone the repository:

git clone https://github.com/Baran7511/python-store-management-system.git

2. Navigate to the project directory:

cd python-store-management-system

3. Install the required dependencies:

pip install -r requirements.txt

4. Configure your MySQL and MongoDB connections.

5. Run the application:

python main.py

Author
Baran
Computer Science Student
