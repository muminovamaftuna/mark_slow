import pytest

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль запрещено!")
    return a / b


# --- Автотесты ---

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(4, 3) == 12

def test_divide():
    assert divide(10, 2) == 5

@pytest.mark.slow
def test_add_big_numbers():
    assert add(1000000, 2000000) == 3000000

@pytest.mark.slow
def test_multiply_big_numbers():
    assert multiply(1000, 2000) == 2000000

@pytest.mark.slow
def test_divide_big_numbers():
    assert divide(1000000, 100) == 10000
