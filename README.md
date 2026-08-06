Hotel Reservation Management API

Project to manage hotels, customers, and reservations.

Tech stack

This implementation uses Python :
- Python 3.11
- FastAPI (REST API)
- SQLAlchemy 2.0 (ORM)
- MySQL 8.0+ (SQL database)
- Pydantic v2 (request/response validation, DTOs)
- pytest (unit tests)
- python-jose + bcrypt (JWT authentication)
- Liquibase (schema migrations, SQL-formatted changelogs)

Project Structure :
app/
models/          SQLAlchemy ORM entities (Hotel, Customer, Reservation)
schemas/         Pydantic DTOs (request/response shapes)
repositories/    Data access layer (SQLAlchemy queries)
services/        Business logic and validation rules
routers/         FastAPI endpoints (controllers)
security.py      JWT creation/validation, password hashing
dependencies.py  Dependency-injection wiring (DB session -> repository -> service)
database.py      Engine/session setup, loads app/.env
db_init.py       Quick-start table creation via SQLAlchemy (create_all)
tests/           Unit tests (service layer, mocked repositories)
db/changelog/    Liquibase changelogs (SQL-formatted) — schema migrations
sql/             SQL Challenge answer queries

Create the database configuration file. Copy app/.env.example to app/.env and fill in real values:


DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=<your MySQL password>
DB_NAME=hotelapidb

JWT_SECRET_KEY=<random secret, e.g. `python -c "import secrets; print(secrets.token_hex(32))"`>
ADMIN_USERNAME=admin
ADMIN_PASSWORD_HASH=<bcrypt hash, see below>
To generate the admin password hash:


python -c "from app.security import hash_password; print(hash_password('your-chosen-password'))"
Create the MySQL database (schema itself, not the tables):


CREATE DATABASE hotelapidb CHARACTER SET utf8mb4;
Database configuration — creating the tables
Two options are provided:

Option A — quick start (used during development):


python -m app.db_init
This uses SQLAlchemy's Base.metadata.create_all() against the models directly. Simple, but does not support altering existing tables or versioned rollbacks.

Option B — Liquibase (intended path, bonus feature):
Changelogs are provided in db/changelog/ (SQL-formatted changesets + a YAML master file). They were written and validated for correctness, but could not be executed end-to-end in this environment because Docker Desktop's engine would not start on the development machine (see Known limitations below). To run them once Docker is available:


docker run --rm -v "${PWD}/db/changelog:/liquibase/changelog" liquibase/liquibase \
  --changelog-file=changelog/changelog-master.yaml \
  --url="jdbc:mysql://host.docker.internal:3306/hotelapidb" \
  --username=root --password=<your MySQL password> update
How to run the application

uvicorn app.main:app --reload
API base URL: http://127.0.0.1:8000
Interactive docs (Swagger UI): http://127.0.0.1:8000/docs

How to execute tests

pytest app/tests -v
Tests are true unit tests: repositories are replaced with mocks (unittest.mock.MagicMock), so no database connection is required to run them. Coverage includes the service layer, reservation overlap validation, and customer email-uniqueness validation.

Authentication
Every endpoint requires a JWT bearer token, obtained via /auth/login.


curl -X POST http://127.0.0.1:8000/auth/login -d "username=admin&password=your-chosen-password"
# => {"access_token": "...", "token_type": "bearer"}

curl http://127.0.0.1:8000/hotels -H "Authorization: Bearer <access_token>"
In Swagger UI, use the Authorize button (top right) and paste the credentials once — subsequent requests from the UI include the token automatically.

API examples
Create a hotel


curl -X POST http://127.0.0.1:8000/hotels \
  -H "Authorization: Bearer <token>" -H "Content-Type: application/json" \
  -d '{"name": "Hilton Athens", "city": "Athens", "stars": 5}'
Create a customer


curl -X POST http://127.0.0.1:8000/customers \
  -H "Authorization: Bearer <token>" -H "Content-Type: application/json" \
  -d '{"first_name": "George", "last_name": "Papadopoulos", "email": "george@example.com"}'
Create a reservation


curl -X POST http://127.0.0.1:8000/reservations \
  -H "Authorization: Bearer <token>" -H "Content-Type: application/json" \
  -d '{"hotel_id": 1, "customer_id": 1, "check_in": "2026-08-10", "check_out": "2026-08-15", "total_price": 450.00}'
Search reservations


curl "http://127.0.0.1:8000/reservations/search?city=Athens&status=ACTIVE" \
  -H "Authorization: Bearer <token>"
Cancel a reservation (logical cancellation)


curl -X DELETE http://127.0.0.1:8000/reservations/1 -H "Authorization: Bearer <token>"
SQL Challenge
Answers to the three SQL questions (revenue per hotel, customers with no bookings, top-5 hotels by revenue) are in sql/Queries_Challenge.sql.

Assumptions made
MySQL was used instead of PostgreSQL (spec lists MySQL as acceptable).
Python/FastAPI was used instead of Java/Spring Boot (spec explicitly allows a Python stack of choice).
DELETE /hotels/{id} performs a hard delete, but is blocked with 400 Bad Request if the hotel has any reservations — active or cancelled — attached to it. The spec only mandates logical cancellation for reservations, not hotels; blocking deletion protects reservation history/reporting data from being silently cascade-deleted.
DELETE /customers/{id} does not exist — it is not in the spec's required endpoint list for Customers.
Search checkIn/checkOut parameters are interpreted as a date window, not exact matches: reservations with check_in >= checkIn and check_out <= checkOut are returned.
"Revenue" (SQL Challenge and reporting) means the sum of total_price for ACTIVE reservations only; cancelled reservations are excluded.
Reservation overlap check treats back-to-back bookings as non-overlapping (e.g. an existing 10–15 Jul reservation does not block a new 15–20 Jul reservation for the same customer — check-out day and check-in day may coincide).
JWT authentication protects all endpoints and uses a single admin credential configured via environment variables, rather than a full user-registration system — the spec asks for "JWT Authentication" as a bonus, not user management.
