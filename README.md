# Task 4: Build a REST API with Flask

A lightweight REST API built with Python and Flask to manage user records using in-memory dictionary storage.

## Features & Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/users` | Retrieve all users |
| `GET` | `/users/<id>` | Retrieve a single user by ID |
| `POST` | `/users` | Add a new user |
| `PUT` | `/users/<id>` | Update an existing user |
| `DELETE` | `/users/<id>` | Delete a user by ID |

## Tech Stack
- **Python 3**
- **Flask**
- **cURL / Postman** (for API testing)

## Project Structure
```text
├── app.py              # Flask REST API application
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation