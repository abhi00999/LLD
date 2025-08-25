from typing import Dict

_dictRateLimit: Dict[str, int] = {"plivo": 300, "sns" : 500}

class RateLimiter:
    def __init__(self):
        provider = self.name
        limit = _dictRateLimit.get(provider)