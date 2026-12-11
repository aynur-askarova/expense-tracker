import logging
import os
from dataclasses import dataclass

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@dataclass
class Transaction:
    tx_id: int
    amount: float
    category: str
    tx_type: str  # "income" or "expense"


class Ledger:
    def __init__(self) -> None:
        self._transactions: list[Transaction] = []
        self._next_id: int = 1
        self._currency: str = os.getenv("DEFAULT_CURRENCY", "USD")

    def add_transaction(self, amount: float, category: str, tx_type: str = "expense") -> Transaction:
        """Add a validated income or expense transaction to the ledger."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            logger.error("Invalid amount received: %s", amount)
            raise ValueError("Amount must be a positive number.")

        cleaned_category = category.strip().lower()
        if not cleaned_category:
            logger.error("Empty category received.")
            raise ValueError("Category must not be empty.")

        cleaned_type = tx_type.strip().lower()
        if cleaned_type not in {"income", "expense"}:
            logger.error("Invalid transaction type: %s", tx_type)
            raise ValueError("Transaction type must be 'income' or 'expense'.")

        tx = Transaction(
            tx_id=self._next_id,
            amount=float(amount),
            category=cleaned_category,
            tx_type=cleaned_type,
        )
        self._next_id += 1
        self._transactions.append(tx)
        logger.info("Added transaction #%d (%s, %.2f %s)", tx.tx_id, tx.category, tx.amount, self._currency)
        return tx

    def calculate_balance(self) -> float:
        """Calculate total balance across all recorded transactions."""
        balance = 0.0
        for tx in self._transactions:
            if tx.tx_type == "income":
                balance += tx.amount
            else:
                balance -= tx.amount
        logger.info("Calculated balance: %.2f %s", balance, self._currency)
        return round(balance, 2)

    def filter_by_category(self, category: str) -> list[Transaction]:
        """Return transactions matching a given category name."""
        if not category or not category.strip():
            raise ValueError("Filter category must not be empty.")
        target = category.strip().lower()
        matches = [tx for tx in self._transactions if tx.category == target]
        logger.info("Filtered %d transaction(s) for category '%s'", len(matches), target)
        return matches

    def delete_transaction(self, tx_id: int) -> bool:
        """Delete a transaction by ID; return True if found and removed."""
        if tx_id <= 0:
            raise ValueError("Transaction ID must be a positive integer.")
        for index, tx in enumerate(self._transactions):
            if tx.tx_id == tx_id:
                del self._transactions[index]
                logger.info("Deleted transaction #%d", tx_id)
                return True
        logger.warning("Transaction #%d not found for deletion", tx_id)
        return False

    def list_transactions(self) -> list[Transaction]:
        """Return a copy of all stored transactions."""
        return list(self._transactions)
