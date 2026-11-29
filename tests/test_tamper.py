from src.blockchain import Blockchain

def test_tamper_detection():
    chain = Blockchain()

    chain.add_block("Test Transaction")

    assert chain.is_valid() is True

    chain.chain[1].data = "TAMPERED_DATA"

    assert chain.is_valid() is False

    print("Tamper Detection: PASS")
