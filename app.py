from flask import Flask, render_template_string, request, redirect
from storage import save_expense, load_expenses
from collections import defaultdict
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>💰 Expense Tracker</title>
    <style>
        body { font-family: Arial; margin: 40px; }
        h1 { color: darkgreen; }
        table { border-collapse: collapse; width: 100%; margin-top: 20px; }
        table, th, td { border: 1px solid black; padding: 8px; text-align: left; }
        form { margin-bottom: 20px; }
        .category { font-weight: bold; }
    </style>
</head>
<body>
    <h1>💰 Personal Expense Tracker</h1>
    <form method="POST">
        <input type="number" step="0.01" name="amount" placeholder="Amount" required>
        <input type="text" name="category" placeholder="Category" required>
        <input type="date" name="date">
        <button type="submit">Add Expense</button>
    </form>
    <h2>All Expenses</h2>
    <table>
        <tr><th>Date</th><th>Category</th><th>Amount ($)</th></tr>
        {% for exp in expenses %}
        <tr><td>{{ exp.date }}</td><td>{{ exp.category }}</td><td>{{ "%.2f"|format(exp.amount) }}</td></tr>
        {% endfor %}
    </table>
    <h2>Total by Category</h2>
    <table>
        <tr><th>Category</th><th>Total ($)</th></tr>
        {% for cat, total in totals.items() %}
        <tr><td class="category">{{ cat }}</td><td>{{ "%.2f"|format(total) }}</td></tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        amount = float(request.form["amount"])
        category = request.form["category"].title()
        date = request.form["date"] or datetime.today().strftime("%Y-%m-%d")
        save_expense(amount, category, date)
        return redirect("/")

    expenses = load_expenses()
    totals = defaultdict(float)
    for exp in expenses:
        totals[exp["category"]] += exp["amount"]

    return render_template_string(HTML_TEMPLATE, expenses=expenses, totals=totals)

if __name__ == "__main__":
    app.run(debug=True)
