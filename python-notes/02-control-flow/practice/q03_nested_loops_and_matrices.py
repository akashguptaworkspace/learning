"""
Practice 3: Nested Loops, Early Exit Strategies & 2D Matrix Problems
Run: python3 q03_nested_loops_and_matrices.py
"""


def find_in_matrix(matrix: list[list[int]], target: int) -> tuple[int, int] | None:
    """
    Cleanest way to break out of nested loops in Python:
    Wrap in a helper function and `return` immediately!
    """
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            if val == target:
                return (r, c)
    return None


def transpose_matrix(matrix: list[list[int]]) -> list[list[int]]:
    """Transpose an R x C matrix into a C x R matrix."""
    if not matrix or not matrix[0]:
        return []
    rows, cols = len(matrix), len(matrix[0])
    result: list[list[int]] = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(matrix[r][c])
        result.append(new_row)
    return result


def spiral_order(matrix: list[list[int]]) -> list[int]:
    """
    Top-company classic (LeetCode 54):
    Traverse a 2D matrix in clockwise spiral order using boundary pointers.
    """
    if not matrix or not matrix[0]:
        return []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    out: list[int] = []

    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            out.append(matrix[top][c])
        top += 1

        for r in range(top, bottom + 1):
            out.append(matrix[r][right])
        right -= 1

        if top <= bottom:
            for c in range(right, left - 1, -1):
                out.append(matrix[bottom][c])
            bottom -= 1

        if left <= right:
            for r in range(bottom, top - 1, -1):
                out.append(matrix[r][left])
            left += 1

    return out


def pascals_triangle(num_rows: int) -> list[list[int]]:
    """Generate first `num_rows` of Pascal's triangle."""
    triangle: list[list[int]] = []
    for r in range(num_rows):
        row = [1] * (r + 1)
        for c in range(1, r):
            row[c] = triangle[r - 1][c - 1] + triangle[r - 1][c]
        triangle.append(row)
    return triangle


def pyramid_pattern(height: int) -> list[str]:
    """Return centered star pyramid lines of `height`."""
    return [" " * (height - i - 1) + "*" * (2 * i + 1) for i in range(height)]


if __name__ == "__main__":
    grid = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert find_in_matrix(grid, 6) == (1, 2)
    assert find_in_matrix(grid, 99) is None

    assert transpose_matrix([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert spiral_order(grid) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert spiral_order([[1, 2, 3, 4], [5, 6, 7, 8]]) == [1, 2, 3, 4, 8, 7, 6, 5]

    assert pascals_triangle(5) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]

    assert pyramid_pattern(3) == ["  *", " ***", "*****"]

    print("All q03_nested_loops_and_matrices tests passed!")
