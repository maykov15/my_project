import pytest
from app import add

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-2, -3) == -5

def test_add_type_error():
    import pytest
    with pytest.raises(TypeError):
        add(2, "three")