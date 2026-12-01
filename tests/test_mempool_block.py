from src.novacoin.mempool import Mempool


def test_mempool_add_and_get():
    mempool = Mempool()

    tx = {"sender": "A", "receiver": "B", "amount": 10}

    mempool.add_transaction(tx)

    assert mempool.get_transactions() == [tx]


def test_mempool_clear():
    mempool = Mempool()

    tx = {"sender": "A", "receiver": "B", "amount": 10}

    mempool.add_transaction(tx)
    mempool.clear()

    assert mempool.get_transactions() == []
