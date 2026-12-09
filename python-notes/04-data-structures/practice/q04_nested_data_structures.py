"""
Practice 4: Nested Data Structures & Real-World JSON Queries
Run: python3 q04_nested_data_structures.py
"""


def group_employees_by_dept(employees: list[dict[str, object]]) -> dict[str, list[str]]:
    """Transform a list of employee dicts into {dept: [names]}."""
    grouped: dict[str, list[str]] = {}
    for emp in employees:
        dept = str(emp["dept"])
        grouped.setdefault(dept, []).append(str(emp["name"]))
    return grouped


def top_earner_per_dept(employees: list[dict[str, object]]) -> dict[str, str]:
    """Find the highest-paid employee name in each department."""
    best: dict[str, dict[str, object]] = {}
    for emp in employees:
        dept = str(emp["dept"])
        if dept not in best or int(emp["salary"]) > int(best[dept]["salary"]):
            best[dept] = emp
    return {dept: str(emp["name"]) for dept, emp in best.items()}


def safe_nested_get(data: dict, keys: list[str], default: object = None) -> object:
    """Safely traverse nested dicts (like API JSON payloads) without KeyError."""
    cur: object = data
    for k in keys:
        if not isinstance(cur, dict) or k not in cur:
            return default
        cur = cur[k]
    return cur


def flatten_matrix(matrix: list[list[int]]) -> list[int]:
    """Flatten a 2D list using a nested list comprehension (outer -> inner order)."""
    return [val for row in matrix for val in row]


if __name__ == "__main__":
    staff = [
        {"name": "Akash", "dept": "Engineering", "salary": 120000},
        {"name": "Riya", "dept": "Engineering", "salary": 135000},
        {"name": "Kabir", "dept": "Product", "salary": 110000},
    ]

    assert group_employees_by_dept(staff) == {
        "Engineering": ["Akash", "Riya"],
        "Product": ["Kabir"],
    }
    assert top_earner_per_dept(staff) == {"Engineering": "Riya", "Product": "Kabir"}

    payload = {"user": {"profile": {"city": "Pune"}}}
    assert safe_nested_get(payload, ["user", "profile", "city"]) == "Pune"
    assert safe_nested_get(payload, ["user", "address", "zip"], "000000") == "000000"

    assert flatten_matrix([[1, 2], [3, 4], [5]]) == [1, 2, 3, 4, 5]

    print("All q04_nested_data_structures tests passed!")
