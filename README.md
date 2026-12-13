# 🏥 Hospital Management System API

A robust backend REST API built with **FastAPI** and **MySQL** to manage hospital operations. This system allows users to manage departments, doctors, patients, and appointments.

## 🚀 Features
- **Department Management:** Create and view hospital departments (e.g., Cardiology, Neurology).
- **Doctor Management:** Add doctors, assign them to specific departments, and store their license and contact info.
- **Patient Management:** Register patients with their medical and contact details.
- **Appointment Booking:** Schedule appointments between patients and doctors.
- **Conflict Resolution:** Prevents double-booking a doctor at the exact same date and time (returns `409 Conflict`).
- **Data Integrity:** Uses MySQL Foreign Keys to ensure a doctor or patient exists before booking an appointment.

## 🛠️ Tech Stack
- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Python)
- **Database:** [MySQL](https://www.mysql.com/)
- **Database Driver:** PyMySQL
- **Data Validation:** Pydantic
- **Environment Variables:** python-dotenv

## 📂 Project Structure
text
hospital-management/
├── .env                  # Environment variables (DB credentials)
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
└── app/
    ├── api/
    │   └── v1/           # API Route Controllers
    │       ├── appointment.py
    │       ├── department.py
    │       ├── doctor.py
    │       └── patient.py
    ├── core/             # Database connection & configuration
    │   ├── config.py
    │   └── database.py
    └── schemas/          # Pydantic models for data validation
        ├── appointment.py
        ├── department.py
        ├── doctor.py
        └── patient.py

## 📸 Results & Screenshots

### 1. Postman Testing (200 OK Success)
Testing the endpoints via Postman. Below is a successful `POST` request creating a new record and returning the saved JSON data from the MySQL database.

<img width="1273" height="644" alt="image" src="https://github.com/user-attachments/assets/af822f1b-2452-49c0-9e8c-2339afbd09af" />

<img width="989" height="698" alt="image" src="https://github.com/user-attachments/assets/ba6611fc-bbe7-4a1d-ac30-deb77ac5f8dd" />

<img width="990" height="701" alt="image" src="https://github.com/user-attachments/assets/2726ff1f-07a6-41a6-b900-4827311e72a7" />

<img width="982" height="704" alt="image" src="https://github.com/user-attachments/assets/c88293a6-4422-44b1-9e20-d766c29ada69" />

<img width="987" height="699" alt="image" src="https://github.com/user-attachments/assets/1bc648ea-f138-4474-a4f0-ce7f7f0291e7" />

### 2. Database Output
*(Optional: If you want, you can take a screenshot of your MySQL database in MySQL Workbench or the command line showing the tables filled with data, save it as `database.png`, and add it here)*

<img width="479" height="219" alt="image" src="https://github.com/user-attachments/assets/f833a9c8-bf79-4217-86e2-4487229c7584" />



