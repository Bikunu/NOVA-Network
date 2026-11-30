from src.novacoin.mempool import Mempool


def test_mempool_starts_empty():
    mempool = Mempool()

    assert mempool.get_transactions() == []


def test_mempool_can_add_transaction():
    mempool = Mempool()

    tx = "NOVA transaction"
    mempool.add_transaction(tx)

    assert mempool.get_transactions() == [tx]


def test_mempool_clear():
    mempool = Mempool()

    mempool.add_transaction("TX1")
    mempool.add_transaction("TX2")

    mempool.clear()

    assert mempool.get_transactions() == []
