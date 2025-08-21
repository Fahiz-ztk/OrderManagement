Machine Test: Order Management API

Objective
Build a simple Order Management API using Django + Django REST Framework with role-based authentication.

Requirements
- Implement models for Users, Products, Orders, and OrderItems.
- There should be two types of users:
  - Admin: can manage customers, products, and orders.
  - Customer: can register, log in, and place/view their own orders.
- Customers should be able to register and authenticate without using the Django admin panel.
- Admins should be able to create and manage products.
- Orders must be created in a nested style:
  - A customer submits multiple products with quantities in a single order request.
  - Each OrderItem should store the product and quantity.
- The system must return a total amount when retrieving order details.
- Customers should only see their own orders.
- Admins should be able to view and update all orders.
- Do not use Django Admin Panel — everything must be implemented via APIs.
- Authentication: DRF JWT-based authentication must be used.

Deliverables
- Models, migrations, serializers, views, and urls.
- Proper permissions and role-based access control.
- A README with setup instructions and basic usage guide.

Evaluation
- Correct model relationships.
- REST API structure and clarity.
- Role-based authentication and permission handling.
- Correct implementation of business logic (e.g., nested order creation, storing item price, calculating totals).
- Code readability, structure, and documentation.

Setup Instructions
1. Clone the repository:
   git clone <repository_url>
   cd order_management_api

2. Create a virtual environment and activate it:
   python -m venv venv
   source venv/bin/activate   (Linux/Mac)
   venv\Scripts\activate      (Windows)

3. Install dependencies:
   pip install -r requirements.txt

4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

5. Create a superuser:
   python manage.py createsuperuser

6. Start the development server:
   python manage.py runserver

Authentication
- The project uses JWT authentication.
- Obtain a token via the /api/token/ endpoint by providing valid credentials.
- Use the token in the Authorization header as:
  Authorization: Bearer <your_token>

API Endpoints
- POST /api/register/              : Register a new customer
- POST /api/token/                 : Obtain JWT token
- POST /api/token/refresh/         : Refresh JWT token
- GET /api/products/               : List products
- POST /api/products/              : Create a product (Admin only)
- PUT /api/products/<id>/          : Update a product (Admin only)
- DELETE /api/products/<id>/       : Delete a product (Admin only)
- POST /api/orders/                : Create a new order (Customer only)
- GET /api/orders/                 : View customer’s own orders (Customer)
- GET /api/orders/                 : View all orders (Admin)
- PUT /api/orders/<id>/            : Update an order (Admin only)

Notes
- Customers can only view and manage their own orders.
- Admins have full access to manage all users, products, and orders.
