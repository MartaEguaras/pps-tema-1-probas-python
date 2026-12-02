# Práctica de Pruebas en Python: Serie de Fibonacci

## Descripción
Resolución de la actividad de pruebas automatizadas en Python usando `unittest`. El proyecto está separado en dos archivos:

- **`fibo.py`**: Contiene la función `fibonacci(n)`, que calcula la sucesión sin usar listas y devuelve el número entero correspondiente a la posición indicada.
- **`fibotest.py`**: Contiene la clase `Test(unittest.TestCase)` con tres pruebas unitarias para comprobar la posición 9 (`21`), la posición 11 (`55`) y el caso `0` (`0`).

## Ejecución de las pruebas
Ejecuta en la terminal dentro de la carpeta del proyecto:

```bash
python fibotest.py -v