from src.blockchain import Blockchain

def test_blockchain_validation():
    chain = Blockchain()

    assert chain.is_valid() is True

    print("Blockchain Validation: PASS")
