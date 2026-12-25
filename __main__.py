import argparse
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

RULES = {
    "Groceries": ("grocery", "supermarket", "mart", "hypermarket"),
    "Transport": ("taxi", "metro", "fuel", "petrol", "parking", "uber", "careem"),
    "Dining": ("restaurant", "cafe", "coffee", "pizza", "food", "talabat"),
    "Shopping": ("mall", "clothing", "amazon", "noon", "electronics"),
    "Bills": ("electricity", "water", "internet", "phone", "utility"),
    "Education": ("book", "course", "tuition", "university", "stationery"),
}

def categorize(description):
    text = description.casefold()
    for category, keywords in RULES.items():
        if any(keyword in text for keyword in keywords):
            return category
    return "Other"

def load_transactions(path):
    transactions = []
    with Path(path).open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        required = {"date", "description", "amount"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError("CSV must contain date, description, and amount columns.")
        for row_number, row in enumerate(reader, start=2):
            try:
                amount = Decimal(row["amount"].strip())
            except (InvalidOperation, AttributeError):
                raise ValueError(f"Invalid amount on CSV row {row_number}.")
            transactions.append({
                "date": row["date"].strip(),
                "description": row["description"].strip(),
                "amount": amount,
                "category": categorize(row["description"]),
            })
    return transactions

def summarize(transactions):
    income = sum((t["amount"] for t in transactions if t["amount"] > 0), Decimal("0"))
    expenses = -sum((t["amount"] for t in transactions if t["amount"] < 0), Decimal("0"))
    by_category = defaultdict(Decimal)
    for transaction in transactions:
        if transaction["amount"] < 0:
            by_category[transaction["category"]] += -transaction["amount"]
    return income, expenses, income - expenses, dict(by_category)

def main():
    parser = argparse.ArgumentParser(description="Analyze a local transaction CSV.")
    parser.add_argument("--file", default="sample_transactions.csv", help="Path to transaction CSV")
    args = parser.parse_args()

    try:
        transactions = load_transactions(args.file)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    income, expenses, net, categories = summarize(transactions)
    print("\nPennyPilot — spending overview")
    print(f"Income:   {income:.2f}")
    print(f"Expenses: {expenses:.2f}")
    print(f"Net:      {net:.2f}")
    print("\nSpending by category")
    if not categories:
        print("  No expenses found.")
    for category, total in sorted(categories.items(), key=lambda item: item[1], reverse=True):
        print(f"  {category:<14} {total:.2f}")

if __name__ == "__main__":
    main()
