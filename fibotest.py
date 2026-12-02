import unittest
from fibo import fibonacci


class Test(unittest.TestCase):

    def test_fibonacci_posicion_9(self):
        """Comprueba que la 9ª posición de Fibonacci devuelve 21."""
        resultado_obtenido = fibonacci(9)
        resultado_esperado = 21
        self.assertEqual(resultado_obtenido, resultado_esperado)

    def test_fibonacci_posicion_11(self):
        """Comprueba que la 11ª posición de Fibonacci devuelve 55."""
        resultado_obtenido = fibonacci(11)
        resultado_esperado = 55
        self.assertEqual(resultado_obtenido, resultado_esperado)

    def test_fibonacci_caso_cero(self):
        """Comprueba que n = 0 devuelve 0 (entero, sin lista)."""
        self.assertEqual(fibonacci(0), 0)


if __name__ == "__main__":
    unittest.main()