Order Management API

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
   python manage.py createsuperuser ( For admin role )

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
