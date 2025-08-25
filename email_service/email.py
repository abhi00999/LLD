from typing import List

class Email:
    def __init__(
            self,
            to: str,
            body: str,
            cc: List[str] = [],
            bcc: List[str] = [],
    ):
        self.to = to
        self.body = body
        self.cc = cc
        self.bcc = bcc