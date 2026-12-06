import os
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# EXPENSE SHARING SYSTEM
# Required files:
# data/expenses.csv
# data/payments.csv
# data/refunds.csv
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

EXPENSE_FILE = os.path.join(DATA_DIR, "expenses.csv")
PAYMENT_FILE = os.path.join(DATA_DIR, "payments.csv")
REFUND_FILE = os.path.join(DATA_DIR, "refunds.csv")


def load_csv(file_path, required_columns, file_name):
    """Load a CSV file and check that its required columns exist."""
    if not os.path.exists(file_path):
        raise SystemExit(f"Error: {file_name} was not found: {file_path}")

    data = pd.read_csv(file_path)

    missing = [column for column in required_columns if column not in data.columns]
    if missing:
        raise SystemExit(f"Error: Missing columns in {file_name}: {missing}")

    if data.empty:
        raise SystemExit(f"Error: {file_name} is empty.")

    return data


def validate_status(data, column, file_name):
    data[column] = data[column].astype(str).str.strip().str.title()
    valid_statuses = ["Completed", "Pending"]

    if not data[column].isin(valid_statuses).all():
        raise SystemExit(
            f"Error: {file_name} status must be Completed or Pending."
        )


def money(value):
    return round(float(value), 2)


# -------------------- 1. LOAD DATA --------------------

expense_columns = [
    "expense_id", "date", "description", "category",
    "payer", "amount", "participants"
]

payment_columns = [
    "payment_id", "date", "from_user", "to_user",
    "amount", "status"
]

refund_columns = [
    "refund_id", "date", "expense_id",
    "received_by", "amount", "status"
]

expenses = load_csv(EXPENSE_FILE, expense_columns, "expenses.csv")
payments = load_csv(PAYMENT_FILE, payment_columns, "payments.csv")
refunds = load_csv(REFUND_FILE, refund_columns, "refunds.csv")


# -------------------- 2. VALIDATE EXPENSES --------------------

print("\n========== EXPENSE DATA VALIDATION ==========")

if expenses[expense_columns].isnull().any().any():
    raise SystemExit("Error: Missing values found in expenses.csv.")

expenses["amount"] = pd.to_numeric(expenses["amount"], errors="coerce")

if expenses["amount"].isnull().any() or (expenses["amount"] <= 0).any():
    raise SystemExit("Error: Expense amounts must be valid numbers greater than zero.")

if expenses["expense_id"].duplicated().any():
    raise SystemExit("Error: Duplicate expense ID found.")

expenses["payer"] = expenses["payer"].astype(str).str.strip()
expenses["participants"] = expenses["participants"].astype(str).str.strip()

people = set()

for index, row in expenses.iterrows():
    participants = [p.strip() for p in row["participants"].split("|")]

    if not participants or any(not p for p in participants):
        raise SystemExit("Error: Every expense must have valid participant names.")

    if len(participants) != len(set(participants)):
        raise SystemExit("Error: Duplicate participant in an expense.")

    if row["payer"] not in participants:
        raise SystemExit(
            f"Error: Payer {row['payer']} must be included in the participants "
            f"for expense ID {row['expense_id']}."
        )

    people.update(participants)

print("Expense validation completed successfully.")
print("\nEXPENSE DATA")
print(expenses.to_string(index=False))
print("\nTotal expense records:", len(expenses))
print("Gross expenses: Rs.", money(expenses["amount"].sum()))


# -------------------- 3. VALIDATE PAYMENTS --------------------

print("\n========== PAYMENT DATA VALIDATION ==========")

if payments[payment_columns].isnull().any().any():
    raise SystemExit("Error: Missing values found in payments.csv.")

payments["amount"] = pd.to_numeric(payments["amount"], errors="coerce")

if payments["amount"].isnull().any() or (payments["amount"] < 0).any():
    raise SystemExit("Error: Payment amounts must be valid numbers zero or greater.")

if payments["payment_id"].duplicated().any():
    raise SystemExit("Error: Duplicate payment ID found.")

payments["from_user"] = payments["from_user"].astype(str).str.strip()
payments["to_user"] = payments["to_user"].astype(str).str.strip()
validate_status(payments, "status", "payments.csv")

for _, row in payments.iterrows():
    if row["from_user"] not in people or row["to_user"] not in people:
        raise SystemExit("Error: Payment contains a person not found in expenses.")
    if row["from_user"] == row["to_user"]:
        raise SystemExit("Error: Sender and receiver cannot be the same person.")

print("Payment validation completed successfully.")
print("\nPAYMENT DETAILS")
print(payments.to_string(index=False))


# -------------------- 4. VALIDATE REFUNDS --------------------

print("\n========== REFUND DATA VALIDATION ==========")

if refunds[refund_columns].isnull().any().any():
    raise SystemExit("Error: Missing values found in refunds.csv.")

refunds["amount"] = pd.to_numeric(refunds["amount"], errors="coerce")

if refunds["amount"].isnull().any() or (refunds["amount"] < 0).any():
    raise SystemExit("Error: Refund amounts must be valid numbers zero or greater.")

if refunds["refund_id"].duplicated().any():
    raise SystemExit("Error: Duplicate refund ID found.")

refunds["received_by"] = refunds["received_by"].astype(str).str.strip()
validate_status(refunds, "status", "refunds.csv")

if not refunds["expense_id"].isin(expenses["expense_id"]).all():
    raise SystemExit("Error: Refund refers to an unknown expense ID.")

if not refunds["received_by"].isin(people).all():
    raise SystemExit("Error: Refund receiver is not found in the expense participants.")

print("Refund validation completed successfully.")
print("\nREFUND DETAILS")
print(refunds.to_string(index=False))


# -------------------- 5. APPLY COMPLETED REFUNDS --------------------
# A completed refund reduces the original expense and the amount
# actually borne by the person who received the refund.
# Pending refunds are displayed but are not included in calculations.

completed_refunds = refunds[refunds["status"] == "Completed"].copy()
pending_refunds = refunds[refunds["status"] == "Pending"].copy()

refund_by_expense = completed_refunds.groupby("expense_id")["amount"].sum().to_dict()
refund_received_by_person = (
    completed_refunds.groupby("received_by")["amount"].sum().to_dict()
)

expenses["net_amount"] = expenses.apply(
    lambda row: row["amount"] - refund_by_expense.get(row["expense_id"], 0),
    axis=1
)

if (expenses["net_amount"] < 0).any():
    raise SystemExit("Error: Completed refunds cannot exceed the original expense amount.")

print("\nCompleted refunds total: Rs.", money(completed_refunds["amount"].sum()))
print("Pending refunds total: Rs.", money(pending_refunds["amount"].sum()))


# -------------------- 6. CALCULATE FAIR CONTRIBUTIONS --------------------

fair_share = {person: 0.0 for person in people}

for _, row in expenses.iterrows():
    participants = [p.strip() for p in row["participants"].split("|")]
    share = row["net_amount"] / len(participants)

    for person in participants:
        fair_share[person] += share

# Actual amount paid = expense payments made - completed refunds received.
actual_paid = {person: 0.0 for person in people}

for _, row in expenses.iterrows():
    actual_paid[row["payer"]] += row["amount"]

for person, refund_amount in refund_received_by_person.items():
    actual_paid[person] -= refund_amount

print("\n========== INDIVIDUAL FAIR CONTRIBUTIONS ==========")

for person in sorted(people):
    print(f"{person}: Rs. {money(fair_share[person])}")


# -------------------- 7. SETTLEMENT BEFORE TRANSFERS --------------------

balance = {}

print("\n========== SETTLEMENT SUMMARY ==========")

for person in sorted(people):
    balance[person] = actual_paid[person] - fair_share[person]

    print(f"\nPerson: {person}")
    print("Net amount paid: Rs.", money(actual_paid[person]))
    print("Fair contribution: Rs.", money(fair_share[person]))
    print("Balance: Rs.", money(balance[person]))

    if balance[person] > 0.005:
        print("Status: Should receive money")
    elif balance[person] < -0.005:
        print("Status: Should pay money")
    else:
        print("Status: Settled")


# -------------------- 8. APPLY COMPLETED PAYMENTS --------------------

completed_payments = payments[payments["status"] == "Completed"].copy()
pending_payments = payments[payments["status"] == "Pending"].copy()

for _, row in completed_payments.iterrows():
    balance[row["from_user"]] += row["amount"]
    balance[row["to_user"]] -= row["amount"]

print("\n========== PAYMENT STATUS ==========")
print("\nCompleted payments:")
print(completed_payments.to_string(index=False) if not completed_payments.empty else "None")

print("\nPending payments:")
print(pending_payments.to_string(index=False) if not pending_payments.empty else "None")

print("\n========== REMAINING SETTLEMENT ==========")

for person in sorted(people):
    remaining = money(balance[person])
    print(f"\n{person}: Rs. {remaining}")

    if remaining > 0.005:
        print("Should receive money")
    elif remaining < -0.005:
        print("Should pay money")
    else:
        print("Fully settled")

# -------------------- SETTLEMENT RECOMMENDATIONS --------------------

print("\n========== RECOMMENDED SETTLEMENT TRANSACTIONS ==========")

creditors = [
    [person, round(amount, 2)]
    for person, amount in balance.items()
    if amount > 0.005
]

debtors = [
    [person, round(-amount, 2)]
    for person, amount in balance.items()
    if amount < -0.005
]

i = 0
j = 0

if not creditors and not debtors:
    print("All members are settled.")
else:
    while i < len(debtors) and j < len(creditors):
        payment_amount = min(debtors[i][1], creditors[j][1])
        payment_amount = round(payment_amount, 2)

        print(
            f"{debtors[i][0]} pays "
            f"{creditors[j][0]}: Rs. {payment_amount:.2f}"
        )

        debtors[i][1] = round(debtors[i][1] - payment_amount, 2)
        creditors[j][1] = round(creditors[j][1] - payment_amount, 2)

        if debtors[i][1] < 0.005:
            i += 1

        if creditors[j][1] < 0.005:
            j += 1

# -------------------- 9. DATA VISUALIZATION --------------------

print("\n========== DATA VISUALIZATION ==========")

category_expenses = expenses.groupby("category")["net_amount"].sum()
individual_expenses = expenses.groupby("payer")["amount"].sum()

# Bar chart: category-wise net expenses
plt.figure(figsize=(8, 5))
category_expenses.plot(kind="bar")
plt.title("Net Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Amount (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "category_expenses.png"))
plt.show()
plt.close()

# Pie chart: category-wise net expense distribution
plt.figure(figsize=(7, 7))
category_expenses[category_expenses > 0].plot(
    kind="pie", autopct="%1.1f%%", startangle=90
)
plt.title("Net Expense Distribution by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "expense_distribution.png"))
plt.show()
plt.close()

# Bar chart: amount initially paid by each person
plt.figure(figsize=(8, 5))
individual_expenses.plot(kind="bar")
plt.title("Expenses Initially Paid by Each Person")
plt.xlabel("Person")
plt.ylabel("Amount (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "individual_contributions.png"))
plt.show()
plt.close()

print("Three charts saved in the project folder:")
print("1. category_expenses.png")
print("2. expense_distribution.png")
print("3. individual_contributions.png")


# -------------------- 10. SPENDING INSIGHTS --------------------

print("\n========== SPENDING INSIGHTS ==========")

total_net_expense = expenses["net_amount"].sum()
gross_expense = expenses["amount"].sum()

print("Gross expenses: Rs.", money(gross_expense))
print("Completed refunds: Rs.", money(completed_refunds["amount"].sum()))
print("Net expenses after refunds: Rs.", money(total_net_expense))

if not category_expenses.empty:
    highest_category = category_expenses.idxmax()
    lowest_category = category_expenses.idxmin()

    print("Highest spending category:", highest_category)
    print("Amount: Rs.", money(category_expenses.max()))
    print("Lowest spending category:", lowest_category)
    print("Amount: Rs.", money(category_expenses.min()))

print("Average original expense: Rs.", money(expenses["amount"].mean()))

print("\nCategory-wise spending percentage:")
if total_net_expense > 0:
    for category, amount in category_expenses.items():
        percentage = (amount / total_net_expense) * 100
        print(f"{category}: {money(percentage)}%")

if not individual_expenses.empty:
    highest_payer = individual_expenses.idxmax()
    print("\nHighest initial payer:", highest_payer)
    print("Amount paid: Rs.", money(individual_expenses.max()))


# -------------------- 11. FAIRNESS ANALYSIS --------------------

print("\n========== FAIRNESS ANALYSIS ==========")

for person in sorted(people):
    difference = actual_paid[person] - fair_share[person]

    print(f"\nPerson: {person}")
    print("Expected contribution: Rs.", money(fair_share[person]))
    print("Net actual payment: Rs.", money(actual_paid[person]))
    print("Difference: Rs.", money(difference))

    if difference > 0.005:
        print("Result: Paid more")
    elif difference < -0.005:
        print("Result: Paid less")
    else:
        print("Result: Fair contribution")

print("\nExpense Sharing System completed successfully.")
