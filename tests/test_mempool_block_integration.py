from src.blockchain import Blockchain
from src.novacoin.mempool import Mempool
from src.novacoin.wallet import Wallet


def test_mempool_transactions_move_into_block():
    wallet_a = Wallet()
    wallet_b = Wallet()
    wallet_c = Wallet()

    tx1 = wallet_a.create_transaction(wallet_b.address, 10)
    tx2 = wallet_b.create_transaction(wallet_c.address, 5)

    mempool = Mempool()
    assert mempool.add_transaction(tx1) is True
    assert mempool.add_transaction(tx2) is True

    blockchain = Blockchain()
    blockchain.add_block_from_mempool(mempool)

    assert blockchain.chain[-1].data == [tx1, tx2]
    assert mempool.get_transactions() == []
    assert blockchain.is_valid() is True
