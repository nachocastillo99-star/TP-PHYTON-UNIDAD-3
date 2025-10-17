divisible_por_3 = lambda x: x % 3 == 0

num = int(input("Ingrese un número: "))
if divisible_por_3(num):
    print("El número es divisible por 3.")
else:
    print("El número NO es divisible por 3.")
