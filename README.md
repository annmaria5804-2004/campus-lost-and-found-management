# Campus Lost and Found Management System

A simple console-based **Campus Lost and Found Management System** developed using Python and MySQL. This project helps students report lost and found items, search for items, view reported items, and update item status when an item is returned.

## Technologies Used

- **Python** – Programming language
- **Object-Oriented Programming (OOP)** – Class, objects, and methods
- **MySQL** – Database management
- **MySQL Connector** – Connecting Python with MySQL

## Features

1. **Report Lost Item** – Add details of lost items.
2. **Report Found Item** – Register items found on campus.
3. **View All Items** – Display all reported lost and found items.
4. **Search Item** – Search for an item using its name.
5. **Mark as Returned** – Update the status of an item when it is returned.
6. **Exit** – Close the application.

## Project Structure

```text
campus-lost-and-found-management/
│
├── OOPs_MySQL/
│   └── main.py
│
├── Basic_Python/
│
└── README.md
```

## Database Setup

Create a MySQL database named `campus_db` and a table named `items`.

```sql
CREATE DATABASE campus_db;

USE campus_db;

CREATE TABLE items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type VARCHAR(20),
    name VARCHAR(100),
    location VARCHAR(100),
    person VARCHAR(100),
    contact VARCHAR(20),
    status VARCHAR(20) DEFAULT 'Pending'
);
```

## Installation

Install the required Python package:

```bash
pip install mysql-connector-python
```

## Database Configuration

Configure your MySQL connection in `main.py`:

```python
host="localhost",
user="root",
password="root",
database="campus_db"
```

Update the password according to your MySQL setup.

## Run the Project

```bash
python OOPs_MySQL/main.py
```

## Concepts Practiced

- Python Classes and Objects
- Methods and Object Creation
- Conditional Statements
- Loops
- MySQL CRUD Operations (Create, Read, Update)
- Database Connectivity using Python

## Project Purpose

This project was developed for practicing Python Object-Oriented Programming and MySQL database connectivity through a practical real-world application.