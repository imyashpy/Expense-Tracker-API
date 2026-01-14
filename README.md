# Expense Tracker API

A simple and lightweight **RESTful API** built with **FastAPI** to manage personal expenses.

## Features

- **Add** new expenses  
- **View** all expenses or a specific expense by ID  
- **Update** existing expenses  
- **Delete** expenses  

Uses **Pydantic models** for data validation and **HTTPException** for proper error handling.

## Tech Stack

- Python 3.x  
- FastAPI  
- Pydantic  

## API Endpoints

| Method | Endpoint              | Description                  |
|--------|----------------------|------------------------------|
| GET    | `/`                  | Check server status          |
| GET    | `/expenses`          | Get all expenses             |
| GET    | `/my_expenses/{id}`  | Get expense by ID            |
| POST   | `/add_expense`       | Add a new expense            |
| PUT    | `/expenses/{id}`     | Update expense by ID         |
| DELETE | `/expenses/{id}`     | Delete expense by ID         |

**Note:** This project uses an in-memory list for storage. For production, connect a proper database.
