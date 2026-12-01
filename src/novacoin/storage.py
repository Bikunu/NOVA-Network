import json
from pathlib import Path


class BlockchainStorage:
    def __init__(self, file_path="data/blockchain.json"):
        self.file_path = Path(file_path)

    def save(self, blockchain):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        data = []

        for block in blockchain.chain:
            data.append({
                "index": block.index,
                "previous_hash": block.previous_hash,
                "data": block.data,
                "timestamp": block.timestamp,
                "hash": block.hash,
            })

        self.file_path.write_text(
            json.dumps(data, indent=2),
            encoding="utf-8",
        )

    def load(self, blockchain):
        data = json.loads(
            self.file_path.read_text(encoding="utf-8")
        )

        blockchain.chain.clear()

        for item in data:
            from src.blockchain import Block

            block = Block(
                index=item["index"],
                previous_hash=item["previous_hash"],
                data=item["data"],
                timestamp=item["timestamp"],
            )

            if block.hash != item["hash"]:
                raise ValueError("Stored block hash mismatch")

            blockchain.chain.append(block)

        return blockchain
