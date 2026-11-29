from src.novacoin.wallet import Wallet


def test_wallet_has_address():
    wallet = Wallet()

    assert len(wallet.address) == 40
    assert wallet.address


def test_wallet_keys_are_unique():
    wallet1 = Wallet()
    wallet2 = Wallet()

    assert wallet1.private_key != wallet2.private_key
    assert wallet1.address != wallet2.address


def test_wallet_can_sign():
    wallet = Wallet()

    signature = wallet.sign("NOVA TEST")

    assert len(signature) == 64
    assert signature
