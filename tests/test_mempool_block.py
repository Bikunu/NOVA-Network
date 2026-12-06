from src.novacoin.mempool import Mempool
from src.novacoin.wallet import Wallet


def test_mempool_add_and_get():
    mempool = Mempool()
    wallet = Wallet()

    tx = wallet.create_transaction("B", 10)

    assert mempool.add_transaction(tx) is True
    assert mempool.get_transactions() == [tx]


def test_mempool_clear():
    mempool = Mempool()
    wallet = Wallet()

    tx = wallet.create_transaction("B", 10)
    assert mempool.add_transaction(tx) is True

    mempool.clear()

    assert mempool.get_transactions() == []
