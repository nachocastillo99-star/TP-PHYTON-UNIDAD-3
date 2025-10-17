def dias_mes(dia, mes, anio):
    if mes == 2:
        if (anio % 400 == 0) or (anio % 4 == 0 and anio % 100 != 0):
            return 29
        else:
            return 28
    elif mes in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    else:
        return 30

# Programa principal
d = int(input("Día: "))
m = int(input("Mes: "))
a = int(input("Año: "))

print(f"El mes {m} tiene {dias_mes(d, m, a)} días.")
