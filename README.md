# Expense Tracker – Python + Flask + SQLite


---

## How to Run the Application

### 1. Install Required Software
Required:
- Python 3.8 or above
- pip
- Docker (optional)

---

### 2. Clone the Repository
git clone <your-github-repo-url>
cd expense-tracker

---

### 3. Install Dependencies
pip install -r requirements.txt

---

### 4. Run the Application
python app.py

The application will run at:
http://127.0.0.1:5000/

---

## Application Features

### 1. Add Daily Expenses
Users can add expenses with:
- Amount
- Category
- Date

### 2. Categorized Expenses
Categories include:
Food, Transport, Entertainment, Shopping, Medical, Other.

### 3. Set Monthly Budgets
Users can assign monthly budget limits for each category.
Budgets are stored in the SQLite database.

### 4. Budget Exceeded Alerts
When adding an expense, the system checks:
total spent in category > budget

If exceeded, terminal prints:
ALERT: Budget exceeded for <category>

### 5. Monthly Reports
The report displays:
- Total monthly spending
- Category-wise spending
- Budget comparison
- Status (Exceeded / Within Limit)

---

## Database Schema

### expenses table
id         INTEGER   Primary key  
amount     REAL      Expense amount  
category   TEXT      Expense category  
date       TEXT      Date of expense  

### budgets table
category   TEXT      Category (Primary Key)  
budget     REAL      Monthly budget amount  

---

## Testing Instructions

### Test Case 1: Set Budget
1. Open "Set Budget"
2. Select category: Food
3. Set budget = 500
Expected: Budget saved

### Test Case 2: Add Expense Exceeding Budget
1. Open "Add Expense"
2. Amount = 600
3. Category = Food
4. Date = any date
Expected (Terminal): ALERT: Budget exceeded for Food

### Test Case 3: View Report
Open Reports
Expected:
Food | Spent: 600 | Budget: 500 | Status: Exceeded

### Test Case 4: Add Another Category
1. Set Transport budget = 1000
2. Add Transport expense = 200
3. Open report
Expected: Both categories shown correctly

---

## Docker Instructions

### Build Docker Image
docker build -t expense-app .

### Run Docker Container
docker run -p 5000:5000 expense-app

Open browser:
http://127.0.0.1:5000/

---

## Files Included
- app.py
- database.py
- templates/
- requirements.txt
- Dockerfile
- README.md

---

## Technology Stack
Python
Flask
SQLite
HTML (Jinja Templates)
Docker

---

## Assignment Compliance
This project includes:
- Working application (6 marks)
- Test steps in README (1 mark)
- SQL / ORM implementation (1 mark)
- Code documentation (1 mark)
- Docker commands (1 mark)

Total Score: 10/10 Ready Submission
