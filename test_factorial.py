"""
Pruebas unitarias para la función factorial.
"""
import pytest
from factorial import factorial

def test_factorial_cero():
    """El factorial de 0 debe ser 1."""
    assert factorial(0) == 1

def test_factorial_uno():
    """El factorial de 1 debe ser 1."""
    assert factorial(1) == 1

def test_factorial_cinco():
    """El factorial de 5 debe ser 120."""
    assert factorial(5) == 120

def test_factorial_negativo():
    """Debe lanzar un ValueError al usar números negativos."""
    with pytest.raises(ValueError):
        factorial(-1)