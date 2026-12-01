from src.blockchain import Blockchain
from src.novacoin.mempool import Mempool


def test_mempool_transactions_can_be_added_to_blockchain():
    mempool = Mempool()
    blockchain = Blockchain()

    tx1 = {"sender": "A", "receiver": "B", "amount": 10}
    tx2 = {"sender": "B", "receiver": "C", "amount": 5}

    mempool.add_transaction(tx1)
    mempool.add_transaction(tx2)

    blockchain.add_block(mempool.get_transactions())

    assert len(blockchain.chain) == 2
    assert blockchain.chain[-1].data == [tx1, tx2]
    assert blockchain.is_valid()
git status --short
git status --short


