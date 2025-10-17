import datetime

def fecha_larga(tupla_fecha):
    dia, mes, anio = tupla_fecha
    fecha = datetime.date(anio, mes, dia)
    return fecha.strftime("%A %d de %B de %Y").capitalize()

print(fecha_larga((8, 10, 2025)))
