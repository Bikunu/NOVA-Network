class TransactionValidator:
    @staticmethod
    def validate(transaction):
        if transaction is None:
            return False

        if isinstance(transaction, dict):
            sender = transaction.get("sender")
            receiver = transaction.get("receiver")
            amount = transaction.get("amount")
        else:
            sender = getattr(transaction, "sender", None)
            receiver = getattr(transaction, "receiver", None)
            amount = getattr(transaction, "amount", None)

        if not isinstance(sender, str) or not sender:
            return False

        if not isinstance(receiver, str) or not receiver:
            return False

        if sender == receiver:
            return False

        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            return False

        if amount <= 0:
            return False

        if isinstance(transaction, dict):
            return True

        verify = getattr(transaction, "verify", None)
        if not callable(verify):
            return False

        try:
            return verify() is True
        except Exception:
            return False

    @staticmethod
    def validate_signed(transaction):
        """Accept only transaction objects with a valid signature."""
        if transaction is None or isinstance(transaction, dict):
            return False

        return TransactionValidator.validate(transaction)
