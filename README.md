# 💰 Expense Sharing System

A Python-based Expense Sharing System inspired by Google Pay expense-sharing features. It helps groups manage shared expenses, calculate fair contributions, track payments and refunds, and identify who needs to pay or receive money.

The project uses Python data science libraries to analyze expenses and visualize spending patterns.

## 📌 1. Project Overview

The Expense Sharing System simplifies the process of managing group expenses. It divides expenses equally among participants, tracks completed and pending transactions, adjusts expenses based on refunds, and generates settlement recommendations.

## 🎯 2. Objectives

- Manage group expenses using CSV files.
- Calculate fair contributions among participants.
- Track completed and pending payments.
- Handle completed and pending refunds.
- Identify users who paid more or less than their fair share.
- Generate settlement recommendations.
- Visualize spending patterns using charts.

## 🛠️ 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data handling and analysis |
| Matplotlib | Data visualization |
| CSV | Dataset storage |
| Jupyter Notebook |	Exploratory Data Analysis (EDA) |

## 📂 4. Project Structure

```text
Expense_Sharing_System/
│
├── main.py
├── README.md
├── Expense_Sharing_Analysis.ipynb
├── requirements.txt
│
├── data/
│   ├── expenses.csv
│   ├── payments.csv
│   └── refunds.csv
│
├── category_expenses.png
├── expense_distribution.png
└── individual_contributions.png
```

## 📊 5. Dataset Description

### Sample Input and Output

**Sample Input:**

The system uses three CSV files:

- `expenses.csv` – Contains five group expense records.
- `payments.csv` – Contains completed and pending payments.
- `refunds.csv` – Contains completed and pending refunds.

**Sample Output:**

| Description | Amount |
|---|---:|
| Gross Expenses | ₹6,000 |
| Completed Refunds | ₹500 |
| Pending Refunds | ₹100 |
| Net Expenses | ₹5,500 |

**Fair Contributions:**

| Participant | Contribution |
|---|---:|
| Snega | ₹1,433.33 |
| Priya | ₹2,033.33 |
| Divya | ₹2,033.33 |

**Settlement Recommendations:**

- Divya pays Snega ₹833.33.
- Priya pays Snega ₹333.33.

The system also generates three charts to analyze category-wise expenses, expense distribution, and individual contributions.
The project uses three CSV datasets.

### Expenses Dataset
Contains:
- Expense ID
- Date
- Description
- Category
- Payer
- Amount
- Participants

### Payments Dataset
Contains:
- Payment ID
- Date
- Sender
- Receiver
- Amount
- Payment Status

### Refunds Dataset
Contains:
- Refund ID
- Date
- Expense ID
- Refund Receiver
- Amount
- Refund Status

The sample dataset contains five expense records involving three participants: Snega, Priya, and Divya.

## 🔍 6. Data Preprocessing and Validation

Pandas is used to load and process the CSV datasets.

The system performs the following validations:

- Checks whether required CSV files exist.
- Verifies required column names.
- Identifies missing values.
- Validates numeric expense, payment, and refund amounts.
- Checks duplicate IDs.
- Validates participant names.
- Checks payment and refund statuses.
- Verifies refund expense IDs.

Invalid records are handled using validation messages.

## 🧮 7. Expense Sharing Methodology

The project implements equal expense splitting.

**Formula:**

Fair Share = Net Expense / Number of Participants

**Example:**

If an expense of ₹900 is shared among three people:

Each person's share = ₹900 / 3 = ₹300.

Completed refunds are deducted from the original expense before calculating fair contributions. Pending refunds are excluded from the calculation.

## 💳 8. Payment and Refund Handling

### Payment Handling
- Completed payments update settlement balances.
- Pending payments are displayed but are not included in completed settlement calculations.

### Refund Handling
- Completed refunds reduce the original expense.
- The refund amount is deducted from the actual payment of the person who received it.
- Pending refunds are excluded from the current calculation.

## 📈 9. Data Science and Visualization

The project includes a separate Jupyter Notebook (`Expense_Sharing_Analysis.ipynb`) for Exploratory Data Analysis (EDA).

The analysis covers:
- Dataset inspection using Pandas.
- Missing value and duplicate checks.
- Statistical summary of expense amounts.
- Category-wise and individual spending analysis.
- Payment and refund status analysis.
- Expense percentage calculations.
- Data visualization using Matplotlib.
- Identification of spending patterns and key insights.
  
The project uses Pandas for expense analysis and Matplotlib to generate three visualizations.

### Chart 1: Category-wise Expenses

Shows the net amount spent in each category.

![Category-wise Expenses](category_expenses.png)

### Chart 2: Expense Distribution

Displays the percentage of expenses spent in different categories using a pie chart.

![Expense Distribution](expense_distribution.png)

### Chart 3: Individual Contributions

Compares the initial expenses paid by each participant.

![Individual Contributions](individual_contributions.png)

## 📋 10. Sample Results and Insights

### Expense Summary

| Description | Amount |
|---|---:|
| Gross Expenses | ₹6,000 |
| Completed Refunds | ₹500 |
| Pending Refunds | ₹100 |
| Net Expenses | ₹5,500 |

### Fair Contributions

| Participant | Fair Contribution |
|---|---:|
| Snega | ₹1,433.33 |
| Priya | ₹2,033.33 |
| Divya | ₹2,033.33 |

### Remaining Settlement

| Participant | Balance |
|---|---:|
| Snega | +₹1,166.67 |
| Priya | -₹333.33 |
| Divya | -₹833.33 |

**Note:**
- Positive balance means the participant should receive money.
- Negative balance means the participant should pay money.

### Spending Insights

- Highest spending category: Travel
- Lowest spending category: Transport
- Highest initial payer: Snega

## ⚖️ 11. Fairness Analysis

The system compares each participant's actual net payment with their fair contribution.

This helps identify:

- Participants who paid more than their share.
- Participants who paid less than their share.
- Participants whose contributions are settled.

The system also generates recommended settlement transactions to simplify repayments.

## 🚧 12. Challenges Faced

- Handling multiple participants in a single expense.
- Calculating equal contributions accurately.
- Managing completed and pending payments.
- Adjusting expenses after refunds.
- Avoiding incorrect settlement calculations.
- Generating meaningful expense visualizations.

## 🚀 13. Future Improvements

- Develop a graphical user interface.
- Add user registration and login.
- Integrate online payment functionality.
- Support weighted expense splitting.
- Store data in a database.
- Generate downloadable expense reports.

## 🏁 14. Conclusion

The Expense Sharing System provides a simple and effective method to manage group expenses. It calculates fair contributions, tracks payments and refunds, identifies outstanding balances, and visualizes spending patterns.

This project demonstrates the practical application of Python, Pandas, and Matplotlib in expense management and data analysis.

---

**Developed using Python | Pandas | Matplotlib | CSV**
