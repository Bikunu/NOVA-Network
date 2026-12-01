from src.blockchain import Blockchain
from src.novacoin.storage import BlockchainStorage


def test_blockchain_save_and_load(tmp_path):
    file_path = tmp_path / "blockchain.json"

    blockchain = Blockchain()
    blockchain.add_block({"message": "NOVA TEST"})

    storage = BlockchainStorage(file_path)
    storage.save(blockchain)

    loaded = storage.load(Blockchain())

    assert loaded.is_valid() is True
    assert len(loaded.chain) == 2
    assert loaded.chain[1].data == {"message": "NOVA TEST"}
