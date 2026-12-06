from src.novacoin.mempool import Mempool
from src.novacoin.wallet import Wallet


def make_transaction(receiver="Bob", amount=10):
    wallet = Wallet()
    return wallet.create_transaction(receiver, amount)


def test_mempool_starts_empty():
    mempool = Mempool()
    assert mempool.get_transactions() == []


def test_mempool_can_add_transaction():
    mempool = Mempool()
    tx = make_transaction()

    assert mempool.add_transaction(tx) is True
    assert mempool.get_transactions() == [tx]


def test_mempool_clear():
    mempool = Mempool()

    tx1 = make_transaction("Bob", 10)
    tx2 = make_transaction("Charlie", 20)

    mempool.add_transaction(tx1)
    mempool.add_transaction(tx2)

    mempool.clear()

    assert mempool.get_transactions() == []
