def menor_unico(a, b, c):
    lista = [a, b, c]
    menor = min(lista)
    if lista.count(menor) == 1:
        return menor
    else:
        return -1

# Programa principal
a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))
c = int(input("Ingrese el tercer número: "))

print("Resultado:", menor_unico(a, b, c))
