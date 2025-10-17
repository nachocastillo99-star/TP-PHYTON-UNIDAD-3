def triangulo(n):
    for i in range(1, n + 1):
        print("*" * i)

def triangulo_invertido(n):
    for i in range(n, 0, -1):
        print("*" * i)

n = int(input("Ingrese el número de filas: "))
triangulo(n)
triangulo_invertido(n)
