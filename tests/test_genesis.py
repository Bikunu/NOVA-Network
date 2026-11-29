from src.blockchain import Blockchain

def test_genesis():
    chain = Blockchain()

    assert len(chain.chain) == 1
    assert chain.is_valid()

    print("Genesis Block: PASS")
    print("Blockchain Integrity: PASS")
