def mostrar_bienvenida():
    print("=" * 60)
    print("          SISTEMA DE CÁLCULO DE PRÉSTAMOS")
    print("=" * 60)
    print("\n¡Bienvenido! Este programa te ayudará a calcular el interés")
    print("y el monto total a pagar de tu préstamo.\n")
    print("-" * 60)


def solicitar_dato_positivo(mensaje, tipo=float):
    while True:
        try:
            valor = tipo(input(mensaje))
            if valor > 0:
                return valor
            print("Error: El valor debe ser mayor a cero.")
        except ValueError:
            if tipo is int:
                print("Error: Por favor ingresa un número entero válido (ej. 6, 12, 24).")
            else:
                print("Error: Por favor ingresa solo números válidos (ej. 5000 o 3.5).")


def calcular_cuota_mensual(cantidad, tasa_decimal, meses):
    return cantidad * (tasa_decimal / (1 - (1 + tasa_decimal) ** -meses))


def generar_tabla_amortizacion(cantidad, tasa_decimal, meses, cuota):
    print("\n" + "=" * 78)
    print(f"{'Mes':<6} | {'Cuota':>14} | {'Interés':>14} | {'Abono Capital':>16} | {'Saldo Restante':>16}")
    print("-" * 78)

    saldo = cantidad
    total_interes = 0
    total_pagado = 0

    for mes in range(1, meses + 1):
        interes_mes = saldo * tasa_decimal
        abono_capital = cuota - interes_mes
        saldo = max(0, saldo - abono_capital)
        total_interes += interes_mes
        total_pagado += cuota
        print(f"{mes:<6} | ${cuota:>13,.2f} | ${interes_mes:>13,.2f} | ${abono_capital:>15,.2f} | ${saldo:>15,.2f}")

    print("=" * 78)
    print("\nRESUMEN DEL PRÉSTAMO:")
    print(f"  • Monto solicitado:   ${cantidad:,.2f}")
    print(f"  • Total de intereses: ${total_interes:,.2f}")
    print(f"  • Monto total pagado: ${total_pagado:,.2f}")
    print("-" * 60)


def main():
    mostrar_bienvenida()

    cantidad = solicitar_dato_positivo("1. ¿Cuánto dinero solicitaste?: $", float)
    meses = solicitar_dato_positivo("2. ¿A cuántos meses de plazo pediste el préstamo?: ", int)
    interes = solicitar_dato_positivo("3. ¿Cuál es la tasa de interés mensual que te dieron (%)?: ", float)

    print("-" * 60)
    print("¡Datos registrados correctamente!")

    tasa_decimal = interes / 100
    cuota = calcular_cuota_mensual(cantidad, tasa_decimal, meses)
    print(f"\nTu cuota mensual fija será de: ${cuota:,.2f}")

    generar_tabla_amortizacion(cantidad, tasa_decimal, meses, cuota)


if __name__ == "__main__":
    main()
