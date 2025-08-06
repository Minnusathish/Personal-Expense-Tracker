import csv

FILE_NAME = "expenses.csv"

def save_expense(amount, category, date):
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, date])

def load_expenses():
    expenses = []
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                expenses.append({"amount": float(row[0]), "category": row[1], "date": row[2]})
    except FileNotFoundError:
        pass
    return expenses
