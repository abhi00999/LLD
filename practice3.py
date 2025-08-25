from abc import ABC, abstractmethod
from dataclasses import dataclass

# Strategy interface
class FeeStrategy(ABC):
    @abstractmethod
    def fee(self, amount: int) -> int: ...

# Concrete strategies
class FlatFee(FeeStrategy):
    def __init__(self, flat: int): self.flat = flat
    def fee(self, amount: int) -> int: return self.flat

class PercentFee(FeeStrategy):
    def __init__(self, pct: float): self.pct = pct
    def fee(self, amount: int) -> int: return int(amount * self.pct)

class TieredFee(FeeStrategy):
    def __init__(self, pct: float): 
        self.pct = pct
    def fee(self, amount: int) -> int: 
        if amount > 0 and amount <= 999:
            return 5
        elif amount> 999 and amount < 9999:
            return 0.01 * amount
        else:
            return 0.005 * amount

# Context uses a strategy (dependency injection)
@dataclass
class TransferService:
    strategy: FeeStrategy
    def total(self, amount: int) -> int:
        return amount + self.strategy.fee(amount)

svc = TransferService(PercentFee(0.02))
assert svc.total(10000) == 10200
