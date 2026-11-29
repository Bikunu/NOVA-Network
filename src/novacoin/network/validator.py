class BlockValidator:
    @staticmethod
    def validate(block):
        if block.hash != block.calculate_hash():
            return False

        return True
