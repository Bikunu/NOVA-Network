from src.blockchain import Block
from src.novacoin.network.validator import BlockValidator


def test_validator_accepts_valid_block():
    block = Block(
        index=1,
        previous_hash="genesis-hash",
        data="NOVA test block",
    )

    assert BlockValidator.validate(block) is True


def test_validator_rejects_tampered_block():
    block = Block(
        index=1,
        previous_hash="genesis-hash",
        data="NOVA test block",
    )

    block.data = "TAMPERED"

    assert BlockValidator.validate(block) is False
