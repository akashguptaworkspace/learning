"""
Practice 4: Abstract Base Classes (abc.ABC), Enum & Real-World Plugin Pattern
Run: python3 q04_abstract_classes_and_oop_design.py
"""

from abc import ABC, abstractmethod
from enum import Enum


class PaymentStatus(Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"


class PaymentGateway(ABC):
    """Abstract interface: subclasses MUST implement `charge`."""

    @abstractmethod
    def charge(self, amount: float) -> PaymentStatus:
        ...


class StripeGateway(PaymentGateway):
    def charge(self, amount: float) -> PaymentStatus:
        return PaymentStatus.SUCCESS if amount > 0 else PaymentStatus.FAILED


class UpiGateway(PaymentGateway):
    def charge(self, amount: float) -> PaymentStatus:
        return PaymentStatus.SUCCESS if 0 < amount <= 100_000 else PaymentStatus.FAILED


def checkout(gateway: PaymentGateway, amount: float) -> str:
    """Polymorphic function: works with ANY PaymentGateway subclass."""
    status = gateway.charge(amount)
    return f"Checkout {status.value}"


if __name__ == "__main__":
    # Cannot instantiate an abstract class directly
    try:
        PaymentGateway()  # type: ignore[abstract]
        assert False, "Expected TypeError for abstract class"
    except TypeError:
        pass

    # Incomplete subclass also raises TypeError on instantiation
    class BrokenGateway(PaymentGateway):
        pass

    try:
        BrokenGateway()  # type: ignore[abstract]
        assert False, "Expected TypeError for incomplete subclass"
    except TypeError:
        pass

    assert checkout(StripeGateway(), 250.0) == "Checkout success"
    assert checkout(UpiGateway(), 200_000.0) == "Checkout failed"

    print("All q04_abstract_classes_and_oop_design tests passed!")
