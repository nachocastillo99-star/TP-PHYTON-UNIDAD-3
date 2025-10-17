def calcular_vuelto(total, pago):
    if pago < total:
        print("Error: dinero insuficiente.")
        return

    vuelto = pago - total
    billetes = [1000, 500, 200, 100, 50, 10, 5, 2, 1]
    resultado = {}

    for b in billetes:
        cantidad = vuelto // b
        if cantidad > 0:
            resultado[b] = cantidad
        vuelto %= b

    for valor, cant in resultado.items():
        tipo = "billetes" if valor >= 50 else "monedas"
        print(f"{cant} {tipo} de ${valor}")

# Programa principal
total = int(input("Total de la compra: "))
pago = int(input("Importe abonado: "))
calcular_vuelto(total, pago)
