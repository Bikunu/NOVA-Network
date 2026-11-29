from dataclasses import dataclass
from typing import List


@dataclass
class Coin:
    name: str = "NOVA Coin"
    symbol: str = "NOVA"
    decimals: int = 8
    total_supply: int = 21_000_000


class NovaLedger:
    def __init__(self):
        self.coin = Coin()
        self.balances = {}

    def create_account(self, address: str) -> None:
        if address not in self.balances:
            self.balances[address] = 0

    def balance_of(self, address: str) -> int:
        return self.balances.get(address, 0)

    def mint_initial_supply(self, address: str) -> None:
        self.create_account(address)

        if self.balances[address] != 0:
            raise ValueError("Initial supply already assigned")

        self.balances[address] = self.coin.total_supply

    def transfer(self, sender: str, receiver: str, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.create_account(sender)
        self.create_account(receiver)

        if self.balances[sender] < amount:
            raise ValueError("Insufficient balance")

        self.balances[sender] -= amount
        self.balances[receiver] += amount
