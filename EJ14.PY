def actualizar_precios(diccionario, porcentaje):
    return {k: v + v * porcentaje / 100 for k, v in diccionario.items()}

productos = {'pan': 100, 'leche': 200}
print(actualizar_precios(productos, 10))
