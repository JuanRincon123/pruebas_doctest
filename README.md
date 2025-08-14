# Proyecto de Pruebas con Doctest en Python

**Autor:** [Tu Nombre]  
**Centro de Formación:** SENA  
**Fecha:** 13 de agosto de 2025

Este proyecto demuestra cómo realizar **pruebas automáticas** en Python utilizando el módulo integrado `doctest`.  
El objetivo es practicar la escritura de funciones, documentarlas con ejemplos y verificar su funcionamiento automáticamente.

---

## 1. 📂 Estructura del Proyecto


---

## 2. 📜 Descripción del Código

El código define **dos funciones principales**:

1. **`sumar_numeros(num1, num2)`**  
   - Retorna la suma de dos números.
   - Acepta enteros y decimales.
   - Incluye ejemplos de uso que serán validados por `doctest`.

2. **`dividir_numeros(num1, num2)`**  
   - Retorna el resultado de dividir un número entre otro.
   - Lanza un `ZeroDivisionError` si el divisor es cero.
   - Incluye ejemplos de uso que serán validados por `doctest`.

El bloque:
```python
if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)


