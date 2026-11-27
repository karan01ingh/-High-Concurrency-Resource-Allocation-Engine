# 🚀 High-Concurrency Resource Allocation Engine

## **Project Focus:** Backend Security · Concurrency Control · Distributed Systems · Database Consistency


A security-focused backend system built to handle concurrent ticket reservations while preventing unauthorized access, duplicate bookings, and inventory overselling.

**Tech Stack:** Python · FastAPI · PostgreSQL · Redis · Docker · JWT

## 🔑 Core Engineering Features

### 🔐 Security & Access Control
- **JWT Authentication:** Extracts the authenticated user ID from the verified JWT instead of trusting frontend-supplied identity.
- **Role-Based Access Control (RBAC):** Permissions based on User, Organizer, and Admin roles.
- **Public & Private Routes:** Separates publicly accessible APIs from authenticated endpoints.
- **Middleware-Based Security:** Centralized authentication and token validation.
- **Resource Ownership Validation:** Prevents users from accessing or modifying other users' resources.
- **SQL Injection Prevention:** Uses parameterized SQL queries and validated dynamic query fields.

### ⚡ Concurrency & Data Consistency
- **Race Condition Prevention:** Coordinates simultaneous booking requests.
- **Atomic Redis Operations:** Controls ticket inventory during concurrent reservations.
- **Duplicate Booking Prevention:** Uses idempotency handling and booking validation.
- **Database Transactions:** Maintains consistency across booking operations.
- **PostgreSQL Connection Pooling:** Reuses database connections efficiently.
- **Inventory Recovery:** Reconstructs Redis inventory from PostgreSQL when cache data is missing.

## 🏗️ Architecture

```text
             Client
                |
                v
          FastAPI Server
                |
                v
      Authentication Middleware
                |
                v
       Role & Ownership Checks
                |
                v
         Business Logic
                |
          +-----+-----+
          |           |
          v           v
        Redis     PostgreSQL
      Inventory    Persistent
       Control       Storage
```

## ⚙️ Functional Features
- User registration and authentication
- Event creation and management
- Event search and filtering
- Ticket booking and cancellation
- Internal wallet and simulated payments
- Idempotency support

## 🛠️ Local Setup

**1. Clone the repository**
```bash
git clone YOUR_REPOSITORY_URL
cd resource-allocation-engine
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Start PostgreSQL and Redis Docker containers.**

**4. Configure environment variables** in your `.env` file.

**5. Run the application**
```bash
uvicorn main:app --reload
```

API documentation: `http://localhost:8000/docs`

## 🔮 Future Improvements
- Production deployment using Docker Compose
- Load testing with concurrent booking requests
- Monitoring and structured logging
- Automated security and concurrency testing

---
## DB Design
<img width="1536" height="1024" alt="Event Booking System ER Diagram" src="https://github.com/user-attachments/assets/98a308c5-5523-494c-9c3f-2bbf6303137d" />


