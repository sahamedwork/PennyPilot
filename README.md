# PennyPilot

**A beginner-friendly, privacy-first personal finance insights tool.**

PennyPilot is an early-stage Python project that reads a user's own transaction CSV, categorizes spending with transparent rules, and produces a simple monthly summary. It is designed as a small, understandable starting point for exploring practical fintech software.

> **Project status:** MVP / active learning project. The current version uses local CSV files and rule-based categorization. AI-powered categorization and natural-language insights are proposed future features, not implemented features.

## Why build it?

Many people can download a bank statement but find it difficult to turn a long list of transactions into useful spending insights. PennyPilot explores a lightweight way to make that data easier to understand without connecting to a bank or uploading financial data.

## Current features

- Reads transactions from a local CSV file.
- Categorizes common expenses using editable keyword rules.
- Summarizes total spending by category.
- Shows income, expenses, and net cash flow.
- Keeps processing local; no bank connection or external API is used.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m pennypilot --file sample_transactions.csv
```

If running from the repository root, you can also use:

```bash
python -m pennypilot --file sample_transactions.csv
```

## CSV format

The CSV needs these columns:

| date | description | amount |
|---|---|---:|
| 2026-12-01 | Grocery store | -125.50 |
| 2026-12-02 | Part-time work | 900.00 |

Positive amounts are treated as income; negative amounts are treated as expenses. Use your own fictional/sample data when testing. Do not commit real bank statements or personal financial information.

## Example output

```text
PennyPilot — spending overview
Income:   900.00
Expenses: 245.50
Net:      654.50

Spending by category
  Groceries       125.50
  Transport        45.00
  Dining           75.00
```

## Roadmap

- [ ] Add configurable categories and keyword rules.
- [ ] Add CSV validation and clearer error messages.
- [ ] Add charts and monthly comparisons.
- [ ] Explore optional AI-assisted categorization for ambiguous descriptions.
- [ ] Explore natural-language explanations of spending patterns.
- [ ] Add tests for edge cases and unusual CSV formats.

## Where AI could help

The rule-based baseline is intentionally simple and explainable. A future AI layer could suggest categories for unfamiliar merchant descriptions, explain why a transaction was categorized a certain way, and generate a plain-language monthly summary. Any AI feature should be optional, clearly disclosed, and designed to avoid sending sensitive transaction data to an external service without the user's informed consent.

## Contributing

This is an early-stage student project. Issues, suggestions, bug reports, and beginner-friendly contributions are welcome. Please use fictional data in examples and tests.

## Disclaimer

PennyPilot is an educational project, not a financial adviser or accounting tool. It may categorize transactions incorrectly. Review results before relying on them.
