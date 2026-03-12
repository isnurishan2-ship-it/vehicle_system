# Vehicle Inventory & Booking API

## Project Description
This project is a REST API built using Django REST Framework to manage vehicles and bookings.

---

## Setup Steps

Clone the repository

git clone https://github.com/yourusername/vehicle_system.git

Go to project folder

cd vehicle_system

Create virtual environment

python -m venv env

Activate environment

env\Scripts\activate

Install dependencies

pip install -r requirements.txt

---

## Migration Commands

python manage.py makemigrations
python manage.py migrate

---

## Run Project

python manage.py runserver

Open:

http://127.0.0.1:8000/

---

## API Endpoints

### Vehicles

GET /api/vehicles/  
POST /api/vehicles/  
GET /api/vehicles/<id>/  
PUT /api/vehicles/<id>/  
DELETE /api/vehicles/<id>/

### Bookings

GET /api/bookings/  
POST /api/bookings/  
GET /api/bookings/<id>/

---

## Sample Booking JSON

{
 "vehicle": 1,
 "customer_name": "Rahul",
 "customer_phone": "9876543210",
 "start_date": "2026-04-01",
 "end_date": "2026-04-05"
}