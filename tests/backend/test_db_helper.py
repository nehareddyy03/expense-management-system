from backend import db_helper

def test_fetch_expenses_for_date():
    expenses =  db_helper.fetch_expenses_for_date("2024-08-15")
   
    assert len(expenses) == 1
    assert expenses[0]["amount"] == 10.0
    assert expenses[0]["category"] == "Shopping"
    assert expenses[0]["notes"] == "Bought potatoes"


def test_fetch_expenses_for_date_invalid_date():
    expenses = db_helper.fetch_expenses_for_date("9999-08-15")
    
    assert len(expenses) == 0


def test_insert_expense():
    db_helper.insert_expense(
        "2024-12-31",
        100,
        "Testing",
        "Pytest Entry"
    )
    expenses = db_helper.fetch_expenses_for_date("2024-12-31")

    assert len(expenses) > 0


def test_delete_expenses_for_date():
    db_helper.insert_expense(
        "2024-12-30",
        50,
        "Testing",
        "Delete Me"
    )
    db_helper.delete_expenses_for_date("2024-12-30")
    expenses = db_helper.fetch_expenses_for_date("2024-12-30")

    assert len(expenses) == 0


def test_fetch_expense_summary():
    summary = db_helper.fetch_expense_summary(
        "2024-08-01",
        "2024-08-31"
    )

    assert len(summary) > 0

    first_record = summary[0]

    assert "category" in first_record
    assert "total" in first_record


def test_fetch_expense_summary_invalid_range():
    summary = db_helper.fetch_expense_summary("2099-01-01", "2099-12-31")

    assert len(summary) == 0


def test_fetch_monthly_expense_summary():
    summary = db_helper.fetch_monthly_expense_summary()

    assert len(summary) > 0

    first_record = summary[0]

    assert "expense_year" in first_record
    assert "expense_month" in first_record
    assert "total" in first_record


