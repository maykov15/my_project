# app.py
def add(a: int, b: int) -> int:
    """Add two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be integers")
    return a + b

if __name__ == "__main__":
    print("Sum:", add(2, 5))
