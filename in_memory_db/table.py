from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List
from column import Column
from row import Row

@dataclass
class Table:
    tablename: str
    fields: List[Column]