from dataclasses import dataclass


@dataclass(frozen=True)
class Transaction:
    sender: str
    receiver: str
    amount: int

    def to_dict(self):
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
        }
