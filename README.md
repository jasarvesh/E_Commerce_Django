E-commerce Web Application — README
Overview

This repository contains two separate Django projects for a company-level E-commerce platform:

1. Ecommerce (User-side)

Handles buyers and sellers.

Buyer login: Browse products, add to cart, place orders, view history.

Seller login: Add/manage products, manage orders, and use an AI-powered product description generator.

2. ECommerceAdmin (Admin-side)

Admin has full control over the platform.

Can add/remove sellers, manage users, products, and orders.

Ensures only admin can create seller accounts, making it suitable for a managed multi-seller platform.

Prerequisites

Python 3.10+

Django 4.x

MySQL Server

pip

Step 1: Clone the repository
git clone https://github.com/<your-username>/EcommercePlatform.git
cd EcommercePlatform


Replace <your-username> with your repo URL.

You will see two separate folders:

Ecommerce/          # User-side Django project
ECommerceAdmin/     # Admin-side Django project

Step 2: Create a virtual environment
python -m venv venv
# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

Step 3: Install dependencies
Using requirements.txt

If you already have a requirements.txt:

pip install -r requirements.txt


If errors appear

If a dependency is missing (e.g., mysqlclient, django, or requests), install manually:

pip install django mysqlclient requests Pillow


Adjust according to the error messages shown in your terminal.

Step 4: Configure MySQL database

Both projects need MySQL credentials updated separately in their settings.py.

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'ecommerce_db',        # Database name
        'USER': 'your_mysql_user',     # MySQL username
        'PASSWORD': 'your_mysql_pass', # MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}


Create the database before running migrations.

Step 5: Apply migrations
Ecommerce:
cd Ecommerce
python manage.py makemigrations
python manage.py migrate

ECommerceAdmin:
cd ../ECommerceAdmin
python manage.py makemigrations
python manage.py migrate

Step 6: Create superuser for admin
cd ../ECommerceAdmin
python manage.py createsuperuser


Admin uses this account to manage sellers and the platform.

Step 7: Run the servers
Ecommerce (User-side)
cd ../Ecommerce
python manage.py runserver 8000


Accessible at http://127.0.0.1:8000/

ECommerceAdmin (Admin-side)
cd ../ECommerceAdmin
python manage.py runserver 8001


Accessible at http://127.0.0.1:8001/

Only admin can add sellers. Buyers can register themselves. Sellers can login to manage their products and orders.

Features
Buyer

Browse/search products

Add to cart & place orders

View order history

Seller

Add/update/delete products

Manage orders

AI-powered product description generator

Admin

Add/remove sellers

Manage all users and products

Oversee orders and platform settings

Notes

Both projects are independent Django projects; dependencies and migrations are separate.

Ensure MySQL server is running and credentials are correct.

If you encounter missing dependencies during runserver, install them via:

pip install <package_name>


AI description feature may require additional API keys in Ecommerce/settings.py.

For production, collect static files using:

python manage.py collectstatic
