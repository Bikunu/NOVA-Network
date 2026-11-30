class Mempool:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def get_transactions(self):
        return list(self.transactions)

    def clear(self):
        self.transactions.clear()
