# Library Management System

Simple school project using **Python** and **MySQL**.

## Features
- Add / View Students
- Add / View Books
- Issue Book
- Return Book

## Setup
1. Install MySQL and create database:
```sql
CREATE DATABASE library;
USE library;

CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    class VARCHAR(50)
);

CREATE TABLE books (
    book_id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200),
    author VARCHAR(100),
    available BOOLEAN DEFAULT TRUE
);

CREATE TABLE issue (
    issue_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    book_id INT,
    issue_date DATE,
    return_date DATE,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (book_id) REFERENCES books(book_id)
);
```

2. Install Python package:
```bash
pip install mysql-connector-python
```

3. Update password in `main.py` and run:
```bash
python main.py
```
