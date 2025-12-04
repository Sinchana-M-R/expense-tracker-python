from flask import Flask, render_template, request, redirect
from database import setup_db, get_conn

app = Flask(__name__)

setup_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        amount = float(request.form["amount"])
        category = request.form["category"]
        date = request.form["date"]

        conn = get_conn()
        c = conn.cursor()
        c.execute("INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
                  (amount, category, date))
        conn.commit()
        conn.close()

        check_budget(category)

        return redirect("/")

    return render_template("add_expense.html")


@app.route("/set-budget", methods=["GET", "POST"])
def set_budget():
    if request.method == "POST":
        category = request.form["category"]
        budget = float(request.form["budget"])

        conn = get_conn()
        c = conn.cursor()
        c.execute("REPLACE INTO budgets (category, budget) VALUES (?, ?)", (category, budget))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("set_budget.html")


@app.route("/report")
def report():
    conn = get_conn()
    c = conn.cursor()

    c.execute("SELECT SUM(amount) FROM expenses")
    total = c.fetchone()[0] or 0

    c.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    details = c.fetchall()

    categories = []
    for cat, spent in details:
        c.execute("SELECT budget FROM budgets WHERE category=?", (cat,))
        row = c.fetchone()
        budget = row[0] if row else 0
        categories.append((cat, spent, budget))

    conn.close()
    return render_template("report.html", total=total, categories=categories)


def check_budget(category):
    conn = get_conn()
    c = conn.cursor()

    c.execute("SELECT SUM(amount) FROM expenses WHERE category=?", (category,))
    spent = c.fetchone()[0] or 0

    c.execute("SELECT budget FROM budgets WHERE category=?", (category,))
    row = c.fetchone()
    conn.close()

    if not row:
        return

    budget = row[0]

    if spent > budget:
        print(f"⚠ ALERT: Budget exceeded for {category}!")


if __name__ == "__main__":
    app.run(debug=True)
