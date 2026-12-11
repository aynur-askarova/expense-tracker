import pytest

from src.ledger import Ledger


def test_add_and_calculate_balance_happy_path() -> None:
    ledger = Ledger()
    ledger.add_transaction(1000.0, "salary", "income")
    ledger.add_transaction(250.0, "food", "expense")
    assert ledger.calculate_balance() == 750.0


def test_filter_by_category_case_insensitive_and_empty() -> None:
    ledger = Ledger()
    ledger.add_transaction(40.0, "Food", "expense")
    ledger.add_transaction(60.0, "Transport", "expense")

    food_items = ledger.filter_by_category("  FOOD ")
    assert len(food_items) == 1
    assert food_items[0].amount == 40.0
    assert ledger.filter_by_category("travel") == []


def test_delete_transaction_existing_and_missing() -> None:
    ledger = Ledger()
    tx = ledger.add_transaction(15.0, "snacks", "expense")

    assert ledger.delete_transaction(tx.tx_id) is True
    assert ledger.delete_transaction(999) is False


@pytest.mark.parametrize("bad_amount", [0, -10, -0.01, True])
def test_add_transaction_invalid_amount_edge_cases(bad_amount: object) -> None:
    ledger = Ledger()
    with pytest.raises(ValueError, match="positive number"):
        ledger.add_transaction(bad_amount, "food", "expense")  # type: ignore[arg-type]


def test_add_transaction_empty_category_edge_case() -> None:
    ledger = Ledger()
    with pytest.raises(ValueError, match="must not be empty"):
        ledger.add_transaction(20.0, "   ", "expense")
