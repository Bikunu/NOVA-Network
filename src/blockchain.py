import hashlib
import json
import time


class Block:
    def __init__(self, index, previous_hash, data, timestamp=None):
        self.index = index
        self.previous_hash = previous_hash
        self.data = data
        self.timestamp = timestamp or time.time()
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = {
            "index": self.index,
            "previous_hash": self.previous_hash,
            "data": self.data,
            "timestamp": self.timestamp,
        }

        encoded = json.dumps(
            block_data,
            sort_keys=True,
            default=lambda obj: obj.hex() if isinstance(obj, bytes) else obj.__dict__
        ).encode()

        return hashlib.sha256(encoded).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(
            index=0,
            previous_hash="0",
            data={"message": "NOVA Genesis Block"}
        )

    def add_block(self, data):
        previous = self.chain[-1]

        new_block = Block(
            index=len(self.chain),
            previous_hash=previous.hash,
            data=data
        )

        self.chain.append(new_block)

    def add_block_from_mempool(self, mempool):
        transactions = mempool.get_transactions()
        if not transactions:
            return None
        self.add_block(transactions)
        mempool.clear()
        return self.chain[-1]

    def is_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True
