import csv
from datetime import date

def main():
    while True:
        print("===== MENU =====")
        print("1. Add transactions.\n2. View transactions.\n3. Calculate balance.\n4. Exit")
        choice = input("Please select a menu option(1/2/3/4): ")
        if choice == "1":
            add_transaction()
            
        elif choice == "2":
            view_transactions()
            
        elif choice == "3":
            calculate_balance()
        
        elif choice == "4":
            return
        
        else:
            print("Please choose 1, 2, 3, or 4")
            continue
        
def validate_transaction_type(transaction_type): 
    if transaction_type != "Income" and transaction_type != "Expense":
        print('Input must be "Income" or "Expense"')
        return False
    else:
        return True
    
    
def add_transaction():
    # with open("transactions.csv", "a", newline="") as file:
    #     writer = csv.DictWriter(file, fieldnames=["name", "amount", "type", "category", "date"])
    while True:
        transaction_name = input("What is your transaction name? : ").title().strip()
        if not transaction_name:
            print("Input cannot be empty")
        else:
            break

    while True:
        try:
            transaction_nominal = int(input("What is the transaction amount? : "))
            if transaction_nominal > 0:
                break
            elif transaction_nominal <= 0:
                print("The amount must be more than 0")
                continue
        except ValueError:
                print("The amount must be a number!")
                
    while True:
        transaction_type = input("What is your transaction type? [Income/Expense] : ").title().strip()
        if validate_transaction_type(transaction_type):
            break
        
    while True:
        transaction_category = input("What is your transaction category? : ").title().strip()
        if not transaction_category:
            print("Input cannot be empty.")
            continue 
        else:
            break
    with open("transactions.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "amount", "type", "category", "date"])
        transaction_date = date.today().isoformat()
        writer.writerow({"name": transaction_name, "amount": transaction_nominal, "type": transaction_type, "category": transaction_category, "date": transaction_date})

def format_number(number):
    return f"{number:,}".replace(",", ".")

def view_transactions():
    with open("transactions.csv") as file:
        reader = csv.DictReader(file)
        transactions = []
        for data in reader:
            transactions.append(data)
        if not transactions:
            print("No transactions found.")
            return
        print("===== TRANSACTION HISTORY =====")
        print("--------------------------------")
        
        for index, data in enumerate(transactions, start=1):
            print(f"Transaction #{index}\nName: {data['name']}\nAmount: Rp{format_number(int(data['amount']))}\nType: {data['type']}\nCategory: {data['category']}\nDate: {data['date']}\n--------------------------------")
          
def calculate_balance():
    while True:
        try: 
            beginning_balance = int(input("Enter your opening balance: "))
            if beginning_balance < 0:
                print("The beginning balance must be zero or greater.")
                continue
            else:
                break
        except ValueError:
            print("The beginning balance must be a number!")
            continue
    with open("transactions.csv") as file:
        total_income = 0
        total_expenses = 0
        reader = csv.DictReader(file)
        for data in reader:
            if data["type"] == "Income":
                total_income += int(data["amount"])
            elif data["type"] == "Expense":
                total_expenses += int(data["amount"])
        ending_balance = calculate_ending_balance(beginning_balance, total_income, total_expenses)
        print(f"Beginning balance: Rp{format_number(beginning_balance)}\nTotal income: Rp{format_number(total_income)}\nTotal expenses: Rp{format_number(total_expenses)}\nEnding balance: Rp{format_number(ending_balance)}")
           
def calculate_ending_balance(beginning_balance, total_income, total_expenses):
    return beginning_balance + total_income - total_expenses
    
if __name__ == "__main__":
    main()