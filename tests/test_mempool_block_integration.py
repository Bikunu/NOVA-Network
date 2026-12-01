from src.blockchain import Blockchain
from src.novacoin.mempool import Mempool


def test_mempool_transactions_move_into_block():
    mempool = Mempool()
    tx1 = {"sender": "A", "receiver": "B", "amount": 10}
    tx2 = {"sender": "B", "receiver": "C", "amount": 5}
    mempool.add_transaction(tx1)
    mempool.add_transaction(tx2)

    blockchain = Blockchain()
    blockchain.add_block_from_mempool(mempool)

    assert blockchain.chain[-1].data == [tx1, tx2]
    assert mempool.get_transactions() == []
    assert blockchain.is_valid() is True
