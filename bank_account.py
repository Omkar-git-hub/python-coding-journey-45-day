class BankAccount:
    """
    A simple bank account class.

    Attributes
    ----------
    holder_name : str
        Name of the account holder.
    _balance : float
        Current balance of the account (private).

    Methods
    -------
    deposit(amount: float) -> None
        Adds the given amount to the account balance.
    withdraw(amount: float) -> None
        Subtracts the given amount from the account balance if sufficient funds exist.
    get_balance() -> float
        Returns the current account balance.
    __str__() -> str
        Returns a human‑readable representation of the account.
    """

    def __init__(self, holder_name: str, initial_balance: float = 0.0) -> None:
        if not isinstance(holder_name, str):
            raise TypeError("holder_name must be a string")
        if not isinstance(initial_balance, (int, float)):
            raise TypeError("initial_balance must be a number")
        if initial_balance < 0:
            raise ValueError("initial_balance cannot be negative")
        self.holder_name = holder_name
        self._balance = float(initial_balance)

    def deposit(self, amount: float) -> None:
        """
        Deposit money into the account.

        Parameters
        ----------
        amount : float
            Amount to deposit. Must be positive.

        Raises
        ------
        ValueError
            If amount is not positive.
        TypeError
            If amount is not a number.
        """
        if not isinstance(amount, (int, float)):
            raise TypeError("Deposit amount must be a number")
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += float(amount)

    def withdraw(self, amount: float) -> None:
        """
        Withdraw money from the account.

        Parameters
        ----------
        amount : float
            Amount to withdraw. Must be positive and not exceed the current balance.

        Raises
        ------
        ValueError
            If amount is not positive or exceeds the available balance.
        TypeError
            If amount is not a number.
        """
        if not isinstance(amount, (int, float)):
            raise TypeError("Withdrawal amount must be a number")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= float(amount)

    def get_balance(self) -> float:
        """Return the current balance."""
        return self._balance

    def __str__(self) -> str:
        return f"BankAccount(holder_name='{self.holder_name}', balance={self._balance:.2f})"