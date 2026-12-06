# Expense Sharing System

## 1. Project Overview

The Expense Sharing System is a Python-based application inspired by Google Pay expense-sharing features. It helps a group of people manage shared expenses, calculate individual contributions, track payments and refunds, and determine who needs to pay or receive money.

The system uses data science libraries to analyze expenses and visualize spending patterns.

## 2. Objectives

- Manage group expenses using CSV files.
- Calculate fair contributions among participants.
- Track completed and pending payments.
- Handle completed and pending refunds.
- Identify users who paid more or less than their fair share.
- Generate settlement recommendations.
- Visualize spending patterns using charts.

## 3. Technologies Used

- Python – Main programming language.
- Pandas – Data handling and analysis.
- Matplotlib – Data visualization.
- CSV – Dataset storage.

## 4. Project Structure

```text
Expense_Sharing_System/
│
├── main.py
├── README.md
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

## 5. Dataset Description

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
- Payment status

### Refunds Dataset

Contains:
- Refund ID
- Date
- Expense ID
- Refund receiver
- Amount
- Refund status

The sample dataset contains five expense records involving three participants: Snega, Priya and Divya.

## 6. Data Preprocessing and Validation

The system uses Pandas to load and process CSV datasets.

The following validations are performed:

- Check whether required CSV files exist.
- Verify required column names.
- Identify missing values.
- Validate numeric expense, payment and refund amounts.
- Check duplicate IDs.
- Validate participant names.
- Check payment and refund statuses.
- Verify refund expense IDs.

Invalid records are handled using validation messages.

## 7. Expense Sharing Methodology

The project implements equal expense splitting.

Each expense is divided equally among the participants involved in that expense.

**Formula:**

Fair Share = Net Expense / Number of Participants

For example, if an expense is ₹900 shared among three people:

Each person's share = ₹900 / 3 = ₹300.

Completed refunds are deducted from the original expense before calculating the fair contribution. Pending refunds are not included in the calculation.

## 8. Payment and Refund Handling

### Payment Handling

- Completed payments update the settlement balance.
- Pending payments are displayed but are not included in completed settlement calculations.

### Refund Handling

- Completed refunds reduce the original expense.
- The refund amount is deducted from the actual payment of the person who received it.
- Pending refunds are excluded from the current calculation.

## 9. Data Science and Visualization

The project uses Pandas for expense analysis and Matplotlib for generating three charts.

### Chart 1: Category-wise Expenses

Shows the net amount spent in each category.

### Chart 2: Expense Distribution

Displays the percentage of expenses spent in different categories using a pie chart.

### Chart 3: Individual Contributions

Compares the initial expenses paid by each participant.

## 10. Sample Results and Insights

Sample dataset results:

- Gross expenses: ₹6,000
- Completed refunds: ₹500
- Pending refunds: ₹100
- Net expenses: ₹5,500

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

Positive balance means the participant should receive money. Negative balance means the participant should pay money.

### Spending Insights

- Highest spending category: Travel.
- Lowest spending category: Transport.
- Highest initial payer: Snega.

## 11. Fairness Analysis

The system compares each participant's actual net payment with their fair contribution.

This helps identify:
- Participants who paid more than their share.
- Participants who paid less than their share.
- Participants whose contributions are settled.

The system also generates recommended settlement transactions to simplify repayment.

## 12. Challenges Faced

- Handling multiple participants in a single expense.
- Calculating equal contributions accurately.
- Managing completed and pending payments.
- Adjusting expenses after refunds.
- Avoiding incorrect settlement calculations.
- Generating meaningful expense visualizations.

## 13. Future Improvements

- Develop a graphical user interface.
- Add user registration and login.
- Integrate online payment functionality.
- Support weighted expense splitting.
- Store data in a database.
- Generate downloadable expense reports.

## 14. Conclusion

The Expense Sharing System provides a simple and effective method to manage group expenses. It calculates fair contributions, tracks payments and refunds, identifies outstanding balances, and visualizes spending patterns.

The project demonstrates the practical application of Python, Pandas and Matplotlib in expense management and data analysis.
