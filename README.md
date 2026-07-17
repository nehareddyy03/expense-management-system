<!-- # Expense Management System

This project is an expense management system that consists of a Streamlit frontend application and a FastAPI backend server.


## Project Structure

- **README.md**: Provides an overview and instructions for the project.
- **requirements.txt**: Lists the required Python packages.
- **frontend/**: Contains the Streamlit application code.
- **backend/**: Contains the FastAPI backend server code.
- **tests/**: Contains the test cases for both frontend and backend.


## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/expense-management-system.git
   cd expense-management-system
   ```
2. **Install dependencies**:   
   ```commandline
    pip install -r requirements.txt
   ```
3. **Run the FastAPI server**: 
   ```commandline
    uvicorn server:app --reload
   ```
4. **Run the Streamlit app**:   
   ```commandline
    streamlit run frontend/app.py
   ``` -->

# Expense Management System

A full-stack Expense Management System built using **FastAPI**, **Streamlit**, and **MySQL**. The application allows users to record daily expenses, track spending patterns, and analyze expenses through interactive dashboards.

---

## Features

### Expense Tracking
- Add and Update expenses.
- Categorize expenses.
- Add notes for each transaction.
- Store data in MySQL database.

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
- Automated backend and API testing using PyTest.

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
|
├── backend/
│   ├── db_helper.py
│   ├── logging_setup.py
|   └──server.py
|
├── frontend/
│   ├── app.py
│   ├── add_update_ui.py
│   ├── analytics_by_category.py
│   └── analytics_by_months.py
|   
├── tests/
│   ├── backend/
│   │   ├── test_server.py
│   │   └── test_db_helper.py
│   └── conftest.py
│
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/expense-management-system.git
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

This project demonstrates:

- Full-stack Python development
- REST API development using FastAPI
- Frontend development using Streamlit
- MySQL database integration
- Testing with Pytest
- Data analytics and visualization

---

## Author

**Gangumalla Neha Reddy**

GitHub: https://github.com/<your-github-username>

