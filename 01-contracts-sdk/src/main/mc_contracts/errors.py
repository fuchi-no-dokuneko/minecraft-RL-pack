class DomainError(Exception):
    def __init__(self, code, **details):
        super().__init__(code)
        self.code, self.details = code, details

    def result(self):
        ticks = None if self.code == "OUTCOME_UNKNOWN" else 0
        return {"code": self.code, "actual_ticks": ticks, **self.details}
