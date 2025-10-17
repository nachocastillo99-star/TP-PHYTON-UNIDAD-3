def eliminar_numeros(cadena):
    return ''.join([c for c in cadena if not c.isdigit()])

texto = input("Ingrese una cadena: ")
print(eliminar_numeros(texto))
