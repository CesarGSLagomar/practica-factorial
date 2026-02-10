"""
Módulo para el cálculo de la función factorial.
"""

def factorial(n: int) -> int:
    """
    Calcula el factorial de un número entero no negativo.
    Lanza ValueError si el número es negativo.
    """
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if n == 0:
        return 1
    
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
