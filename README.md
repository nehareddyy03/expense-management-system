# Expense Management System

A full-stack Expense Management System built using **FastAPI**, **Streamlit**, and **MySQL**. The application allows users to record daily expenses, track spending patterns, and gain valuable insights through interactive dashboards.

---

## Features

### Expense Tracking
- Add and update expenses.
- Categorize expenses.
- Add notes for each expense.
- Store expense records in a MySQL database.

### Analytics by Category Dashboard
- Category-wise expense breakdown.
- Interactive charts and visualizations.
- Percentage contribution of each category.

### Analytics by Months Dashboard
- Monthly spending trend analysis.
- Month-over-Month (MoM) Growth Analysis.
- Highest and Lowest Spending Insights.

### Backend API
- FastAPI-based REST APIs.
- RESTful endpoints for expense management and analytics.
- MySQL integration for persistent storage.

### Testing
- Automated unit and API tests using PyTest for database operations and REST endpoints.

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | MySQL |
| Visualization | Plotly, Matplotlib |
| Testing | Pytest |
| Language | Python |

---

## Project Structure

```text
expense-management-system/
│
├── backend/
│   ├── db_helper.py
│   ├── logging_setup.py
│   └── server.py
│
├── frontend/
│   ├── app.py
│   ├── add_update_ui.py
│   ├── analytics_by_category.py
│   └── analytics_by_months.py
│  
├── tests/
│   ├── backend/
│   │   ├── test_server.py
│   │   └── test_db_helper.py
│   └── conftest.py
│
├── requirements.txt
└── README.md

```

## REST API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| **GET** | `/expenses/{expense_date}` | Retrieve all expenses for the specified date. |
| **POST** | `/expenses/{expense_date}` | Add or update expenses for the specified date. |
| **GET** | `/monthly_summary` | Retrieve month-wise expense totals for analytics. |
| **POST** | `/analytics_by_category` | Retrieve category-wise expense analysis for a selected date range. |

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/nehareddyy03/expense-management-system.git
cd expense-management-system
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup

Create a MySQL database:

```sql
CREATE DATABASE expense_manager;
USE expense_manager;
```

Create the expenses table:

```sql

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE NOT NULL,
    amount FLOAT NOT NULL,
    category VARCHAR(255) NOT NULL,
    notes TEXT
);
```

Update your database credentials in:

```text
backend/db_helper.py
```

---

## Running the Application

### Start FastAPI Backend

```bash
cd backend
uvicorn server:app --reload
```

Backend URL:

```text
http://localhost:8000
```

### Start Streamlit Frontend

```bash
cd frontend
streamlit run app.py
```

Frontend URL:

```text
http://localhost:8501
```

---

## Running Tests

Run all tests:

```bash
pytest
```

Run with detailed output:

```bash
pytest -v
```

---

## Future Enhancements

- Budget tracking and alerts
- Expense Forecasting
- User authentication
- Export functionality (CSV/PDF)

---

## Learning Outcomes

Through this project, I gained hands-on experience in:

- Building a full-stack Python application
- Building RESTful APIs using FastAPI
- Developing interactive dashboards using Streamlit
- Performing CRUD operations using MySQL
- Writing automated unit and API tests with PyTest
- Analyzing and visualizing data using Plotly and Matplotlib

---

## Author

**Neha Reddy**


