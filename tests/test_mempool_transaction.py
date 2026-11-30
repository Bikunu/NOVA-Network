from src.novacoin.mempool import Mempool
from src.novacoin.transaction import Transaction


def test_mempool_accepts_verified_transaction():
    mempool = Mempool()

    tx = Transaction("sender", "receiver", 10)
    tx.sign("test-private-key")

    assert tx.verify() is True

    mempool.add_transaction(tx)

    assert mempool.get_transactions() == [tx]
