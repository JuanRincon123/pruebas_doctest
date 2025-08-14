"""
Módulo de operaciones básicas con pruebas usando doctest.
Autor: [Tu Nombre]
Centro de Formación: SENA
Fecha: 2025-08-13

Este archivo contiene funciones para sumar y dividir números,
incluyendo ejemplos en los docstrings para que doctest
pueda probar automáticamente el código.
"""

def sumar_numeros(num1, num2):
    """
    Suma dos números.

    Ejemplos:
    >>> sumar_numeros(2, 3)
    5
    >>> sumar_numeros(-1, 1)
    0
    >>> sumar_numeros(2.5, 0.5)
    3.0
    >>> sumar_numeros(0, 0)
    0
    """
    return num1 + num2


def dividir_numeros(num1, num2):
    """
    Divide un número entre otro.

    Ejemplos:
    >>> dividir_numeros(6, 3)
    2.0
    >>> dividir_numeros(5, 2)
    2.5
    >>> dividir_numeros(1, 0)
    Traceback (most recent call last):
    ...
    ZeroDivisionError: division by zero
    """
    return num1 / num2


if __name__ == "__main__":
    # Este bloque solo se ejecuta si corremos este archivo directamente
    import doctest

    print("====================================")
    print("📌 Ejecutando pruebas con doctest...")
    print("====================================\n")

    # Ejecutar las pruebas
    doctest.testmod(verbose=True)

    print("\n✅ Todas las pruebas finalizadas.")
    print("Recuerda: si ves 'passed', el código funciona correctamente.")
