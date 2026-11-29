from src.novacoin.mining import Miner


def test_mining_finds_valid_hash():
    miner = Miner(difficulty=3)

    nonce, block_hash = miner.mine("NOVA TEST")

    assert block_hash.startswith("000")
    assert nonce >= 0
