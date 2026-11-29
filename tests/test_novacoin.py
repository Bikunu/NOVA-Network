from src.novacoin.novacoin import NovaLedger


def test_initial_supply():
    ledger = NovaLedger()

    ledger.mint_initial_supply("miner")

    assert ledger.balance_of("miner") == 21_000_000


def test_transfer():
    ledger = NovaLedger()

    ledger.mint_initial_supply("miner")
    ledger.transfer("miner", "alice", 1000)

    assert ledger.balance_of("miner") == 20_999_000
    assert ledger.balance_of("alice") == 1000


def test_cannot_overspend():
    ledger = NovaLedger()

    ledger.create_account("alice")

    try:
        ledger.transfer("alice", "bob", 1)
        assert False
    except ValueError as error:
        assert str(error) == "Insufficient balance"
