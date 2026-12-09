"""
Practice 2: Inheritance, Cooperative super() MRO, Composition & Polymorphism
Run: python3 q02_inheritance_mro_and_polymorphism.py
"""

from functools import singledispatch


class BaseLogger:
    def log(self, msg: str, trace: list[str]) -> None:
        trace.append(f"Base:{msg}")


class TimestampMixin(BaseLogger):
    def log(self, msg: str, trace: list[str]) -> None:
        trace.append("Timestamp")
        super().log(msg, trace)  # calls NEXT class in MRO, not necessarily parent!


class UppercaseMixin(BaseLogger):
    def log(self, msg: str, trace: list[str]) -> None:
        trace.append("Uppercase")
        super().log(msg.upper(), trace)


class AppLogger(TimestampMixin, UppercaseMixin):
    def log(self, msg: str, trace: list[str]) -> None:
        trace.append("App")
        super().log(msg, trace)


# Composition over Inheritance ("has-a" instead of "is-a")
class Engine:
    def __init__(self, horsepower: int) -> None:
        self.horsepower = horsepower

    def start(self) -> str:
        return f"Engine({self.horsepower}hp) started"


class Car:
    def __init__(self, model: str, engine: Engine) -> None:
        self.model = model
        self.engine = engine  # Car HAS-A Engine

    def drive(self) -> str:
        return f"{self.model}: {self.engine.start()}"


# Pythonic alternative to method overloading: @singledispatch
@singledispatch
def serialize(value: object) -> str:
    return str(value)


@serialize.register(list)
def _(value: list) -> str:
    return ",".join(str(x) for x in value)


@serialize.register(dict)
def _(value: dict) -> str:
    return ";".join(f"{k}={v}" for k, v in value.items())


if __name__ == "__main__":
    mro_names = [c.__name__ for c in AppLogger.__mro__]
    assert mro_names == ["AppLogger", "TimestampMixin", "UppercaseMixin", "BaseLogger", "object"]

    trace: list[str] = []
    AppLogger().log("ok", trace)
    assert trace == ["App", "Timestamp", "Uppercase", "Base:OK"]

    car = Car("Sedan", Engine(180))
    assert car.drive() == "Sedan: Engine(180hp) started"

    assert serialize(42) == "42"
    assert serialize([1, 2, 3]) == "1,2,3"
    assert serialize({"a": 1, "b": 2}) == "a=1;b=2"

    print("All q02_inheritance_mro_and_polymorphism tests passed!")
