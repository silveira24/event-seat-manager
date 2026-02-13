# 🎫 EventSeats API

A robust and scalable RESTful API for event management, focusing on table reservations, ticket sales, and real-time check-in validation. Built with **Django Rest Framework** and secured with **JWT**.

The system implements a strict **Role-Based Access Control (RBAC)** to ensure that sellers, security staff, and managers have specific access levels within the platform.

---

## 🛠 Tech Stack

* **Framework:** [Django 5.x](https://www.djangoproject.com/)
* **API:** [Django Rest Framework (DRF)](https://www.django-rest-framework.org/)
* **Authentication:** [Simple JWT](https://django-rest-framework-simplejwt.readthedocs.io/) (JSON Web Tokens)
* **Filtering:** [Django-filter](https://django-filter.readthedocs.io/) (Advanced specific field search)
* **Containerization:** Docker & Docker Compose
* **Database:** PostgreSQL (Production-ready)

---

## 🔐 Key Features & Permissions

The API is designed with three main user roles:

1.  **Sellers (Vendedores):** Can reserve tables and issue tickets. They can only edit or delete the tickets they sold.
2.  **Security (Seguranças):** Specialized access to the Check-In system. They can validate tickets but are restricted from creating tables or selling tickets.
3.  **Managers (Admin):** Full access to the system, including a **real-time Dashboard** with sales rankings, occupancy rates, and global stats.

---

## 🚀 Getting Started

### Prerequisites
* Docker and Docker Compose installed.

### Installation

1. Clone the repository:
````bash
git clone https://github.com/your-username/eventseats-api.git
cd eventseats-api
````

2. Setup your environment variables (create a `.env` file):
````env
SECRET_KEY=your_django_secret_key
JWT_SECRET_KEY=your_jwt_signing_key
DEBUG=True
````

3. Run the project with Docker:
````bash
docker-compose up --build
````

4. Create a superuser to access the Dashboard:
````bash
docker-compose exec web python manage.py createsuperuser
````

---

## 📡 API Endpoints (Quick Reference)

### Authentication
* `POST /api/token/` - Obtain Access & Refresh tokens.
* `POST /api/token/refresh/` - Refresh your access token.

### Management
* `GET /api/tables/` - List all tables (Supports filtering by `owner`, `number`, `sold_by`).
* `POST /api/tickets/` - Issue a new ticket (Sellers only).
* `POST /api/checkins/` - Validate an attendee entry (Security only).

### Analytics
* `GET /api/dashboard/` - **Dashboard View** (Admin only). Returns stats of tables and tickets sold and checkins.

---

## 🔍 Filtering Examples

The API uses `django-filter` for precise queries (Case-Insensitive):

* Find tables by owner: `GET /api/tables/?owner=john`
* Filter tickets by seller username: `GET /api/tables/?sold_by=vendedor_01`

---

## 📝 License
This project is under the MIT License.

---