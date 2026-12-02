
class BankingError(Exception):
    pass


class AccountNotFoundError(BankingError):
    pass


class InvalidPinError(BankingError):
    pass


class AccountLockedError(BankingError):
    pass


class InsufficientBalanceError(BankingError):
    pass


class DailyLimitExceededError(BankingError):
    pass


class InvalidTransactionError(BankingError):
    pass
