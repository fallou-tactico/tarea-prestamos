print("=" * 60)
print("          SISTEMA DE CÁLCULO DE PRÉSTAMOS")
print("=" * 60)
print("\n¡Bienvenido! Este programa te ayudará a calcular el interés")
print("y el monto total a pagar de tu préstamo.\n")
print("-" * 60)

cantidad = float(input("1. ¿Cuánto dinero solisitaste ?: $"))
meses = int(input("2. ¿A cuántos meses de plazo pediste el prestamo?: "))
interes = float(input("3. ¿Cuál es la tasa de interés mensual que te dieron (%)?: "))

print("-" * 60)
print("¡Datos registrados correctamente!")

tasa_decimal = interes / 100

cuota = cantidad * (tasa_decimal / (1 - (1 + tasa_decimal) ** -meses))
print(f"\nTu cuota mensual fija será de: ${cuota:,.2f}")
