import hashlib


class Miner:
    def __init__(self, difficulty=3):
        self.difficulty = difficulty

    def mine(self, data, nonce=0):
        while True:
            text = f"{data}:{nonce}".encode()
            block_hash = hashlib.sha256(text).hexdigest()

            if block_hash.startswith("0" * self.difficulty):
                return nonce, block_hash

            nonce += 1
