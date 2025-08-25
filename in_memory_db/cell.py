from column import Column
from table import Table
from typing import Any

class Cell:
    def __init__(self, table: Table, column: Column, value: Any):
        ...
    
    def update_value(self):
        ...
    
    def apply_constraints(self):
        ...