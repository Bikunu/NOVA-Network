from src.novacoin.transaction import Transaction


def test_transaction_sign_and_verify():
    tx = Transaction(
        sender="alice",
        receiver="bob",
        amount=10,
    )

    tx.sign("alice-private-key")

    assert tx.signature is not None
    assert tx.verify() is True


def test_transaction_rejects_tampering():
    tx = Transaction(
        sender="alice",
        receiver="bob",
        amount=10,
    )

    tx.sign("alice-private-key")
    tx.amount = 20

    assert tx.verify() is False
