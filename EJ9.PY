def ordenada_desc(lista):
    return lista == sorted(lista, reverse=True)

print(ordenada_desc([9, 7, 5]))  # True
print(ordenada_desc([3, 4, 1]))  # False
