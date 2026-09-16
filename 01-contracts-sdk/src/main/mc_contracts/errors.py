class DomainError(Exception):
    def __init__(self, code, **details):
        super().__init__(code)
        self.code, self.details = code, details

    def result(self):
        return {"code": self.code, "actual_ticks": 0, **self.details}
