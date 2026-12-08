from src.novacoin.transaction import Transaction
from src.novacoin.transaction_validator import TransactionValidator


def test_valid_signed_transaction_is_accepted():
    tx = Transaction("alice", "bob", 10)
    tx.sign("alice-private-key")

    assert TransactionValidator.validate_signed(tx) is True


def test_unsigned_transaction_is_rejected():
    tx = Transaction("alice", "bob", 10)

    assert TransactionValidator.validate_signed(tx) is False


def test_dictionary_transaction_is_rejected():
    tx = {"sender": "alice", "receiver": "bob", "amount": 10}

    assert TransactionValidator.validate_signed(tx) is False


def test_tampered_transaction_is_rejected():
    tx = Transaction("alice", "bob", 10)
    tx.sign("alice-private-key")
    tx.amount = 20

    assert TransactionValidator.validate_signed(tx) is False
