from src.blockchain import Block, Blockchain

def test_transaction_block():
    chain = Blockchain()

    block = Block(
        index=1,
        previous_hash=chain.chain[0].hash,
        data={
            "from": "ALICE",
            "to": "BOB",
            "amount": 10
        }
    )

    chain.chain.append(block)

    assert len(chain.chain) == 2
    assert chain.chain[1].data["amount"] == 10
    assert chain.is_valid()

    print("Transaction Block: PASS")
    print("Blockchain Integrity: PASS")
