original = ["A", "Luis", "Pedro", "Sofía", "Juan"]
eliminar = ["Pedro", "Juan"]

resultado = list(set(original) - set(eliminar))

print("Original:", original)
print("A eliminar:", eliminar)
print("Resultante:", resultado)
