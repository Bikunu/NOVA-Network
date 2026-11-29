import hashlib
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
)


class Transaction:
    def __init__(self, sender, receiver, amount):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.signature = None
        self.public_key = None

    def _payload(self):
        return json.dumps(
            {
                "sender": self.sender,
                "receiver": self.receiver,
                "amount": self.amount,
            },
            sort_keys=True,
        ).encode()

    def sign(self, private_key):
        seed = hashlib.sha256(private_key.encode()).digest()

        key = Ed25519PrivateKey.from_private_bytes(seed)

        self.signature = key.sign(self._payload())
        self.public_key = key.public_key().public_bytes_raw()

    def verify(self):
        if self.signature is None or self.public_key is None:
            return False

        try:
            from cryptography.hazmat.primitives.asymmetric.ed25519 import (
                Ed25519PublicKey,
            )

            key = Ed25519PublicKey.from_public_bytes(self.public_key)

            key.verify(self.signature, self._payload())

            return True

        except Exception:
            return False
