# 🎬 Movie Collection REST API

A RESTful Movie Collection API built using **Flask**, **SQLAlchemy**, and **SQLite**. This project performs complete CRUD operations and was created to understand backend development fundamentals and REST API design.

## 🚀 Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Postman

## ✨ Features

- Create a movie
- Get all movies
- Get a movie by ID
- Update a movie
- Delete a movie

## 🏗️ Architecture

```
Client (Postman)
        │
        ▼
   Flask Server
        │
        ▼
 SQLAlchemy ORM
        │
        ▼
 SQLite Database
```

## 📌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/movies` | Add a movie |
| GET | `/movies` | Get all movies |
| GET | `/movies/<id>` | Get a specific movie |
| PUT | `/movies/<id>` | Update a movie |
| DELETE | `/movies/<id>` | Delete a movie |

## 🧠 Concepts Demonstrated

- REST API Design
- CRUD Operations
- HTTP Methods
- Route Parameters
- JSON Request & Response
- SQLAlchemy ORM
- SQLite Integration
- API Testing with Postman

## 🎯 Purpose

Built to gain hands-on experience with designing REST APIs, integrating databases using SQLAlchemy, and understanding the complete request-response lifecycle in backend development.