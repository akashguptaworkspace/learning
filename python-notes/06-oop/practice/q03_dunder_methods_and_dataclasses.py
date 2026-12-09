"""
Practice 3: Dunder/Magic Methods, __eq__/__hash__, __slots__ & @dataclass
Run: python3 q03_dunder_methods_and_dataclasses.py
"""

from dataclasses import dataclass, field


class Vector2D:
    """Custom class behaving like a native Python numeric & container object."""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        """Unambiguous developer representation (ideally valid Python to recreate)."""
        return f"Vector2D(x={self.x}, y={self.y})"

    def __str__(self) -> str:
        """User-friendly display string used by print() and str()."""
        return f"({self.x}, {self.y})"

    def __add__(self, other: object) -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        # Defining __eq__ sets __hash__ = None unless we define __hash__ explicitly!
        return hash((self.x, self.y))

    def __len__(self) -> int:
        return 2

    def __getitem__(self, index: int) -> int:
        return (self.x, self.y)[index]

    def __call__(self, scale: int) -> "Vector2D":
        """Makes Vector2D instances callable like functions: v(3)."""
        return Vector2D(self.x * scale, self.y * scale)


class SlottedUser:
    """__slots__ avoids per-instance __dict__, cutting memory on millions of objects."""
    __slots__ = ("name", "age")

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


@dataclass
class Task:
    title: str
    tags: list[str] = field(default_factory=list)  # safe mutable default via factory!
    done: bool = False


if __name__ == "__main__":
    v1 = Vector2D(2, 3)
    v2 = Vector2D(2, 3)
    v3 = Vector2D(5, 7)

    assert repr(v1) == "Vector2D(x=2, y=3)"
    assert str(v1) == "(2, 3)"
    assert v1 == v2
    assert (v1 + v3) == Vector2D(7, 10)
    assert len(v1) == 2 and v1[0] == 2 and v1[1] == 3
    assert v1(10) == Vector2D(20, 30)
    assert len({v1, v2, v3}) == 2  # hashable in sets/dicts!

    su = SlottedUser("Akash", 25)
    assert not hasattr(su, "__dict__")
    try:
        su.extra = 123  # type: ignore[attr-defined]
        assert False, "Expected AttributeError on slotted class"
    except AttributeError:
        pass

    t1 = Task("Study OOP")
    t2 = Task("Build API")
    t1.tags.append("python")
    assert t2.tags == []  # isolated thanks to default_factory=list!

    print("All q03_dunder_methods_and_dataclasses tests passed!")
