from src.blockchain import Blockchain

def test_previous_hash_tampering():
    chain = Blockchain()

    chain.add_block("Transaction A")
    chain.add_block("Transaction B")

    assert chain.is_valid() is True

    original_previous_hash = chain.chain[2].previous_hash
    chain.chain[2].previous_hash = "INVALID_PREVIOUS_HASH"

    assert chain.is_valid() is False

    chain.chain[2].previous_hash = original_previous_hash
    assert chain.is_valid() is True

    print("Chain Link Integrity: PASS")
