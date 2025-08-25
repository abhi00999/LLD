from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List, Optional, Dict

# --- Data models ---
@dataclass
class Transaction:
    id: str
    user_id: str
    amount: float
    status: str
    created_at: datetime
    device_id: str
    ip_address: str
    country_code: str

@dataclass
class User:
    id: str
    email: str
    password_hash: str
    country_code: str

# --- Repository / Emitter Interfaces ---
class TransactionStore(ABC):
    @abstractmethod
    def get_recent(self, user_id: str, since: datetime, exclude_id: Optional[str] = None) -> List[Transaction]:
        ...

class UserRepository(ABC):
    @abstractmethod
    def get(self, user_id: str) -> Optional[User]:
        ...

class EventEmitter(ABC):
    @abstractmethod
    def emit(self, event_name: str, payload: Dict) -> None:
        ...

# --- Fraud‐check Strategy Interface ---
class FraudRule(ABC):
    @abstractmethod
    def evaluate(self, txn: Transaction) -> Optional[str]:
        """Return rule name if fraud is detected, else None."""

# --- Concrete Rules ---
class VelocityRule(FraudRule):
    def __init__(self, store: TransactionStore, max_txns: int = 5, window: timedelta = timedelta(minutes=10)):
        self.store = store
        self.max_txns = max_txns
        self.window = window

    def evaluate(self, txn: Transaction) -> Optional[str]:
        since = txn.created_at - self.window
        history = self.store.get_recent(txn.user_id, since, exclude_id=txn.id)
        if len(history) >= self.max_txns:
            return "velocity_rule"
        return None

class NewDeviceRule(FraudRule):
    def __init__(self, store: TransactionStore, lookback: timedelta = timedelta(days=30)):
        self.store = store
        self.lookback = lookback

    def evaluate(self, txn: Transaction) -> Optional[str]:
        since = txn.created_at - self.lookback
        history = self.store.get_recent(txn.user_id, since, exclude_id=txn.id)
        seen_devices = {t.device_id for t in history}
        if seen_devices and txn.device_id not in seen_devices:
            return "new_device_rule"
        return None

# --- Fraud Detection System ---
class FraudDetectionSystem:
    def __init__(self, rules: List[FraudRule], emitter: EventEmitter):
        self.rules = rules
        self.emitter = emitter

    def process(self, txn: Transaction) -> None:
        alerts = [r.evaluate(txn) for r in self.rules]
        triggers = [name for name in alerts if name]
        if triggers:
            self.emitter.emit("fraud_detected", {"transaction_id": txn.id, "rules": triggers})
        else:
            self.emitter.emit("transaction_ok", {"transaction_id": txn.id})

# --- In‐Memory Implementations for Demo ---
class InMemoryTransactionStore(TransactionStore):
    def __init__(self):
        self._txns: List[Transaction] = []

    def add(self, txn: Transaction) -> None:
        self._txns.append(txn)

    def get_recent(self, user_id: str, since: datetime, exclude_id: Optional[str] = None) -> List[Transaction]:
        return [
            t for t in self._txns
            if t.user_id == user_id
               and t.created_at >= since
               and (exclude_id is None or t.id != exclude_id)
        ]

class PrintEventEmitter(EventEmitter):
    def emit(self, event_name: str, payload: Dict) -> None:
        print(f"[{datetime.utcnow().isoformat()}] Event: {event_name}, Payload: {payload}")

# --- Usage Example ---
if __name__ == "__main__":
    store = InMemoryTransactionStore()
    emitter = PrintEventEmitter()
    rules = [
        VelocityRule(store, max_txns=5),
        NewDeviceRule(store)
    ]
    detector = FraudDetectionSystem(rules, emitter)

    # Simulate processing a transaction
    now = datetime.utcnow()
    txn = Transaction(
        id="txn_001",
        user_id="user_123",
        amount=250.0,
        status="pending",
        created_at=now,
        device_id="device_A",
        ip_address="203.0.113.5",
        country_code="IN"
    )
    store.add(txn)
    detector.process(txn)
