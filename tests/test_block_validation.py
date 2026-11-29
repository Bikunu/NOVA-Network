from src.blockchain import Block


def test_block_is_valid_after_creation():
    block = Block(
        index=1,
        previous_hash="genesis-hash",
        data="NOVA test block",
    )

    assert block.hash == block.calculate_hash()


def test_block_detects_tampering():
    block = Block(
        index=1,
        previous_hash="genesis-hash",
        data="NOVA test block",
    )

    block.data = "TAMPERED"

    assert block.hash != block.calculate_hash()
