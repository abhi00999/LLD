from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Protocol
from abc import ABC, abstractmethod

class Level(Enum):
    DEBUG = 10
    INFO  = 20
    WARN  = 30
    ERROR = 40

@dataclass(frozen=True)
class LogRecord:
    level: Level
    msg: str
    ts: datetime = field(default_factory=datetime.now)

class Sink(ABC):
    @abstractmethod
    def write(self, record: LogRecord) -> None:
        ...

class Formatter(Protocol):
    def format(self, record: LogRecord) -> str:
        ...

class SimpleFormatter(Formatter):
    def format(self, record: LogRecord)-> str:
        ts_str = record.ts.strftime("%Y-%m-%d %H:%M:%S")
        return f"[{ts_str}] {record.level.name}: {record.msg}"

class ConsoleSink(Sink):
    def __init__(self, formatter: Formatter):
        self.formatter = formatter

    def write(self, record: LogRecord):
        formatted = self.formatter.format(record)
        print(formatted)

class Logger:
    def __init__(self, sink: Sink, min_level: Level = Level.INFO):
        self.sink = sink
        self.min_level = min_level

    def log(self, level: Level, msg: str):
        record = LogRecord(level=level, msg=msg, ts=datetime.now())
        if level.value >= self.min_level.value:
            self.sink.write(record)

formatter = SimpleFormatter()
sink = ConsoleSink(formatter)
logger = Logger(sink, min_level=Level.DEBUG)

logger.log(Level.INFO, "Hello BitGo!")
logger.log(Level.ERROR, "Something failed")

