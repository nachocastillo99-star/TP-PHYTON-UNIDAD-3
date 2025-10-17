frase = input("Ingrese una frase: ")
palabras = set(frase.lower().split())
ordenadas = sorted(palabras)
print(ordenadas)
