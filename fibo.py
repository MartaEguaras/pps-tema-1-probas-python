def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 1

    anterior = 0
    actual = 1
    contador = 2

    while contador < n:
        siguiente = anterior + actual
        anterior = actual
        actual = siguiente
        contador = contador + 1

    return actual


if __name__ == "__main__":
    posicion = 9
    print(f"Serie de Fibonacci hasta la posición {posicion}:")
    for i in range(1, posicion + 1):
        print(fibonacci(i), end=" ")
    print(f"\nValor en la posición {posicion}: {fibonacci(posicion)}")