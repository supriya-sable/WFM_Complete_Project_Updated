# Waste Food Management System

## About the Project
The Waste Food Management System is a web-based application designed to reduce food wastage by connecting food donors with people or organizations in need. Users can post surplus food,  view available food listings, and request food pickup.

## Objectives
- Reduce food wastage.
- Connect food donors with people in need.
- Make surplus food easier to share.
- Provide a simple platform to manage food donation.

## Technologies Used
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, FastAPI
- **Database:** MySQL

## Features
- User registration and login
- Post surplus food details
- Upload food images
- View available food listings
- Update and manage food posts
- Request food pickup
- Manage pickup requests

## Installation and Setup

### 1. Clone the Repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd WFM
```

### 2. Install Backend Dependencies
```bash
cd Backend
pip install -r requirements.txt
```

### 3. Set Up the Database
- Install and start MySQL.
- Create the database using `Database/create_database.sql`.
- Configure the database connection in `Database_Setup.py`.

### 4. Run the Backend
```bash
uvicorn App:app --reload
```

Backend URL: `http://127.0.0.1:8000`

API Documentation: `http://127.0.0.1:8000/docs`

### 5. Run the Frontend
Open `Frontend/index.html` in your browser.

## Developer
**Supriya Devidas Sable**  
B.Tech Computer Science and Engineering
