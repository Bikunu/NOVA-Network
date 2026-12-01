class TransactionValidator:
    @staticmethod
    def validate(transaction):
        if transaction is None:
            return False
        if transaction.sender == transaction.receiver:
            return False
        if transaction.amount <= 0:
            return False
        if not transaction.verify():
            return False
        return True
