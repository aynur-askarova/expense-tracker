from src.ledger import Ledger


def run_demo() -> None:
    """Run a sample workflow demonstrating the Expense Tracker ledger."""
    print("=== Expense Tracker Mini Demo ===")
    ledger = Ledger()

    ledger.add_transaction(1500.0, "salary", "income")
    ledger.add_transaction(120.5, "groceries", "expense")
    ledger.add_transaction(45.0, "transit", "expense")

    groceries = ledger.filter_by_category("groceries")
    print(f"Groceries transactions count: {len(groceries)}")

    current_balance = ledger.calculate_balance()
    print(f"Current balance: {current_balance:.2f}")

    removed = ledger.delete_transaction(2)
    print(f"Transaction #2 deleted: {removed}")
    print(f"Updated balance: {ledger.calculate_balance():.2f}")


if __name__ == "__main__":
    run_demo()
