import hashlib
import secrets

from .transaction import Transaction


class Wallet:
    def __init__(self):
        self.private_key = secrets.token_hex(32)
        self.address = hashlib.sha256(
            self.private_key.encode()
        ).hexdigest()[:40]

    def sign(self, message):
        payload = f"{self.private_key}:{message}".encode()
        return hashlib.sha256(payload).hexdigest()


    def create_transaction(self, receiver, amount):
        transaction = Transaction(
            sender=self.address,
            receiver=receiver,
            amount=amount,
        )
        transaction.sign(self.private_key)
        return transaction