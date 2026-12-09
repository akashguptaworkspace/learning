"""
Practice 1: Classes, Mutable Class-Attr Trap, @classmethod/@staticmethod & @property
Run: python3 q01_classes_methods_and_encapsulation.py
"""


class BuggyTeam:
    """ANTI-PATTERN: mutable class attribute `members` is shared across ALL instances!"""
    members: list[str] = []

    def __init__(self, name: str) -> None:
        self.name = name


class SafeTeam:
    """PRO PATTERN: create mutable attributes per-instance inside __init__."""
    team_count = 0

    def __init__(self, name: str) -> None:
        self.name = name
        self.members: list[str] = []
        SafeTeam.team_count += 1

    def add_member(self, member: str) -> None:
        self.members.append(member)

    @classmethod
    def get_team_count(cls) -> int:
        return cls.team_count


class BankAccount:
    """Demonstrates @property getter/setter validation + __pin name mangling."""

    def __init__(self, owner: str, balance: float = 0.0, pin: str = "0000") -> None:
        self.owner = owner
        self._balance = 0.0
        self.balance = balance   # routes through setter validation!
        self.__pin = pin         # stored as _BankAccount__pin

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

    @classmethod
    def from_opening_deposit(cls, owner: str, amount_str: str) -> "BankAccount":
        """Alternative constructor using @classmethod."""
        return cls(owner, float(amount_str))

    @staticmethod
    def calculate_interest(principal: float, rate: float) -> float:
        """Pure utility function living on the class namespace (no self/cls)."""
        return round(principal * rate, 2)

    def verify_pin(self, guess: str) -> bool:
        return self.__pin == guess


if __name__ == "__main__":
    # Prove mutable class attribute bug
    b1, b2 = BuggyTeam("Alpha"), BuggyTeam("Beta")
    b1.members.append("Akash")
    assert b2.members == ["Akash"]  # shared!

    # Prove SafeTeam isolates instances
    s1, s2 = SafeTeam("Alpha"), SafeTeam("Beta")
    s1.add_member("Akash")
    assert s1.members == ["Akash"] and s2.members == []
    assert SafeTeam.get_team_count() == 2

    acc = BankAccount.from_opening_deposit("Akash", "1000.0")
    assert acc.balance == 1000.0
    acc.balance = 1500.0
    assert acc.balance == 1500.0

    try:
        acc.balance = -10
        assert False, "Expected ValueError"
    except ValueError:
        pass

    assert acc.verify_pin("0000") is True
    assert not hasattr(acc, "__pin")
    assert getattr(acc, "_BankAccount__pin") == "0000"
    assert BankAccount.calculate_interest(1000, 0.05) == 50.0

    print("All q01_classes_methods_and_encapsulation tests passed!")
