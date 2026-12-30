from project import (
    validate_transaction_type, 
    format_number,
    calculate_ending_balance
)

def test_validate_transaction_type():
    assert validate_transaction_type("Income") == True
    assert validate_transaction_type("Expense") == True
    assert validate_transaction_type("abc") == False
    assert validate_transaction_type("income") ==  False
    assert validate_transaction_type("") == False

def test_format_number():
    assert format_number(15000) == "15.000"
    assert format_number(200000) == "200.000"
    assert format_number(0) == "0"
    assert format_number(1000000) == "1.000.000"
    
def test_calculate_ending_balance():
    assert calculate_ending_balance(15000, 10000, 5000) == 20000
    assert calculate_ending_balance(0, 40000, 10000) == 30000
    assert calculate_ending_balance(0, 0, 0) == 0
    assert calculate_ending_balance(0, 15000, 20000) == -5000