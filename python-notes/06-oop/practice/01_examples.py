"""
06. Object-Oriented Programming (OOP) — Worked Examples (Lessons 1–10)
Run: python3 01_examples.py
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


def lessons_1_to_3_classes_and_methods() -> None:
    """Classes, __init__, self, class vs instance vars, @classmethod & @staticmethod."""
    print("\n--- Lessons 1–3: Classes, Variables & Method Types ---")

    class Employee:
        company = "TechCorp"  # class variable (shared across instances)

        def __init__(self, name: str, salary: float) -> None:
            self.name = name        # instance variable (unique per object)
            self.salary = salary

        def summary(self) -> str:
            return f"{self.name} @ {self.company}: ${self.salary:,.0f}"

        @classmethod
        def from_csv(cls, row: str) -> "Employee":
            name, sal = row.split(",")
            return cls(name.strip(), float(sal))

        @staticmethod
        def is_valid_salary(amount: float) -> bool:
            return amount > 0

    e1 = Employee("Akash", 120_000)
    e2 = Employee.from_csv("Riya, 135000")
    print(e1.summary())
    print(e2.summary())
    print("Valid salary?", Employee.is_valid_salary(50_000))


def lessons_4_to_6_inheritance_mro_and_duck_typing() -> None:
    """Single & Multiple Inheritance, MRO diamond order, and Duck Typing."""
    print("\n--- Lessons 4–6: Inheritance, MRO & Duck Typing ---")

    class A:
        def who(self) -> list[str]:
            return ["A"]

    class B(A):
        def who(self) -> list[str]:
            return ["B"] + super().who()

    class C(A):
        def who(self) -> list[str]:
            return ["C"] + super().who()

    class D(B, C):
        def who(self) -> list[str]:
            return ["D"] + super().who()

    print("D MRO:", [cls.__name__ for cls in D.__mro__])
    print("Cooperative super() trace:", D().who())

    # Duck typing: no shared base class needed
    class EmailAlert:
        def send(self, msg: str) -> str:
            return f"Email: {msg}"

    class SlackAlert:
        def send(self, msg: str) -> str:
            return f"Slack: {msg}"

    for channel in (EmailAlert(), SlackAlert()):
        print(" ", channel.send("Deploy ok"))


def lessons_7_and_8_encapsulation_and_property() -> None:
    """_protected, __private name mangling, and @property validation."""
    print("\n--- Lessons 7–8: Encapsulation & @property ---")

    class Account:
        def __init__(self, balance: float, pin: str) -> None:
            self._balance = balance   # convention: internal
            self.__pin = pin          # name-mangled -> _Account__pin

        @property
        def balance(self) -> float:
            return self._balance

        @balance.setter
        def balance(self, value: float) -> None:
            if value < 0:
                raise ValueError("Balance cannot be negative")
            self._balance = value

    acc = Account(500, "1234")
    acc.balance = 750
    print("Balance:", acc.balance, "| Mangled PIN:", acc._Account__pin)


def lessons_9_and_10_dunders_abc_and_dataclass() -> None:
    """Magic/Dunder methods, abc.ABC, and @dataclass."""
    print("\n--- Lessons 9–10: Dunders, ABC & @dataclass ---")

    @dataclass(frozen=True)
    class Point:
        x: int
        y: int

        def __add__(self, other: "Point") -> "Point":
            return Point(self.x + other.x, self.y + other.y)

    p1, p2 = Point(1, 2), Point(3, 4)
    print("Point add:", p1 + p2, "| Hashable in set:", {p1, p2})

    class Shape(ABC):
        @abstractmethod
        def area(self) -> float:
            ...

    class Square(Shape):
        def __init__(self, side: float) -> None:
            self.side = side

        def area(self) -> float:
            return self.side * self.side

    print("Square area:", Square(5).area())


if __name__ == "__main__":
    lessons_1_to_3_classes_and_methods()
    lessons_4_to_6_inheritance_mro_and_duck_typing()
    lessons_7_and_8_encapsulation_and_property()
    lessons_9_and_10_dunders_abc_and_dataclass()
