# Finance Data Processing and Access Control Backend

## 📌 Overview
This project is a robust, scalable, and well-structured backend system designed for a Finance Dashboard. It provides a secure API for managing financial records, executing complex aggregations for dashboard analytics, and enforcing strict Role-Based Access Control (RBAC). The architecture adheres to clean code principles, ensuring separation of concerns across models, serializers, services, and views.

## 🚀 Features
- **Clean Architecture:** Business logic is decoupled from views and handled in a dedicated service layer (FinanceService).
- **Role-Based Access Control (RBAC):** Comprehensive permission classes ensuring users only access what they are authorized to (Viewer, Analyst, Admin).
- **Financial APIs:** Full CRUD functionality for financial records with built-in filtering (by date, category, type) and search.
- **Dashboard Analytics:** Optimized aggregation APIs utilizing Django ORM (Sum, Count, TruncMonth) to deliver insights like net balance, monthly trends, and category-wise expenses.
- **Authentication:** Secure Token-based authentication using Django REST Framework SimpleJWT.
- **Validation & Error Handling:** Global exception handling for standardized error responses and strict data validation at the serializer level.
- **Soft Deletes:** Records are soft-deleted to maintain data integrity and audit trails.
- **API Documentation:** Auto-generated interactive Swagger UI mapping the entire API surface.
- **Automated Testing:** Unit test suite covering authentication, permissions, and business logic.

## 🛠 Tech Stack
- **Framework:** Django 5.0, Django REST Framework (DRF)
- **Database:** SQLite (Default, modular for PostgreSQL/MySQL)
- **Authentication:** DRF SimpleJWT (JSON Web Tokens)
- **API Documentation:** drf-yasg (Swagger/OpenAPI)
- **Environment Management:** Conda

## 📂 Project Structure
`	ext
├── common/           # Shared utilities, abstract models (BaseModel), global exception handlers
├── core/             # Main Django settings, URL routing, WSGI/ASGI configurations
├── finance/          # Financial records, aggregation services, custom management commands
├── users/            # Custom User model, RBAC roles, JWT authentication, permissions
├── manage.py         # Django project management script
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
`

## ⚙️ Installation & Setup

### 1. Prerequisites
Ensure you have [Conda](https://docs.conda.io/en/latest/) or Miniconda installed on your system.

### 2. Environment Setup
Clone the repository and set up the isolated Conda environment:
``bash
conda create -n finance_env python=3.10 -y
conda activate finance_env
pip install -r requirements.txt
``

### 3. Database Migration
Apply the schemas to the database:
``bash
python manage.py makemigrations users common finance
python manage.py migrate
``

### 4. 🎲 Seed Dummy Data (Optional but Recommended)
To quickly test the APIs and Dashboard, populate the database with realistic dummy data. This custom command generates users for each role and 50 randomized financial records over the last 90 days.
``bash
python manage.py seed_data
``
**Generated Test Accounts:**
| Role | Email | Password |
|---|---|---|
| **Admin** | dmin@example.com | dminpassword |
| **Analyst** | nalyst@example.com | nalystpassword |
| **Viewer** | iewer@example.com | iewerpassword |

### 5. Run the Server
``bash
python manage.py runserver
``

## 🔐 Role & Access Rules
| Feature | Viewer | Analyst | Admin |
|---|:---:|:---:|:---:|
| **Read Records** | ✅ | ✅ | ✅ |
| **View Dashboard Summaries** | ❌ | ✅ | ✅ |
| **Create/Update/Delete Records** | ❌ | ❌ | ✅ |
| **Manage Users** | ❌ | ❌ | ✅ |

## 📖 API Documentation
Once the server is running, interactive API documentation is available at:
- **Swagger UI:** [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)

You can also import the provided postman_collection.json into Postman to explore sample API requests.

## 🧪 Running Tests
To ensure everything is working correctly, run the unit test suite:
``bash
python manage.py test finance
``