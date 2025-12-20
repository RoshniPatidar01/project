# Django Full Stack Web Application

## 📌 Project Overview

This project is a Django-based full stack web application developed as part of a technical assignment.  
It demonstrates backend development using Django, frontend integration using Django templates, and database operations with SQLite.

The application includes a Contact Form, Newsletter Subscription, and an Admin Dashboard for managing user data.

---

## 🛠️ Tech Stack Used

- Backend Framework: Django  
- Frontend: HTML, CSS, Bootstrap  
- Database: SQLite  
- Programming Language: Python  
- Image Handling: Pillow  
- Version Control: Git  

---

## ✨ Features

### 🔹 Contact Form
- Users can submit name, email, and message.
- On submission:
  - Data is saved in the database.
  - User is redirected to the home page.
- Admin can view all contact entries via Django Admin Panel.

### 🔹 Newsletter Subscription
- Users can subscribe by entering their email address.
- Email is stored in the database.
- Admin can view and manage subscribed emails.

### 🔹 Admin Panel
- Django’s built-in admin panel is used.
- Admin can:
  - View Contact Form submissions
  - View Newsletter subscriptions
  - Manage application data easily

---

## 📂 Project Structure

- `manage.py` – Django command-line utility  
- `db.sqlite3` – SQLite database  
- `req.txt` – Project dependencies  
- `templates/` – HTML templates  
- `static/` – CSS and static files  
- `apps/` – Django apps handling Contact & Newsletter functionality  

---

## ⚙️ Installation & Setup

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd project-folder


## ▶️ How to Run the Project

Follow the steps below to run the project locally:

```bash
# Clone the repository
git clone <repository-url>
cd project-folder

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate
# On Windows: venv\Scripts\activate

# Install dependencies
pip install -r req.txt

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run the development server
python manage.py runserver
