# TasteHub: AI-Powered Smart Restaurant & Table Reservation System

**Live Deployed Website:** https://tastehubapp.pythonanywhere.com

A full-stack Django web application for restaurant table bookings, category-based food menu management, and role-based workflows.

## Key Features
- **Role-Based Access Control (RBAC):** Admin, Manager, and Customer roles.
- **Authentication:** Register, login, and logout.
- **Menu CRUD:** Add, view, edit, and delete menu items with image uploads.
- **Table Booking:** Customers reserve tables; managers/admins update status (`Pending`, `Confirmed`, `Cancelled`, `Completed`).
- **AI Description Assistant:** Uses local Ollama (`llama3.2:1b`) when adding menu items.
- **Responsive UI:** Built with HTML5, CSS3, and Bootstrap 4.

## Admin Login Credentials
- **Admin URL:** `/admin/`
- **Username:** `admin`
- **Password:** `TasteHub#2026`

## Project Setup & Commands to Run

git clone https://github.com/abdul810/tastehub-final.git
cd tastehub-final
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

Open http://127.0.0.1:8000/ in your browser.