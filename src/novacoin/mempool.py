from .transaction_validator import TransactionValidator


class Mempool:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        if not TransactionValidator.validate_signed(transaction):
            return False

        self.transactions.append(transaction)
        return True

    def get_transactions(self):
        return list(self.transactions)

    def clear(self):
        self.transactions.clear()

    def size(self):
        return len(self.transactions)
