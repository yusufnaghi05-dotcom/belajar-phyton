while True:
        transaction_type = input("What is your transaction type? [Income/Expense] : ").title()
        if transaction_type != "Income" or transaction_type != "Expense":
            continue
        else:
            break