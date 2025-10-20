Mozuca_capital = 1000.0
Mozuca1_tasa = 0.05
Mozuca2_años = 5
Mozuca3_año_actual = 1

# Ciclo while para calcular interés
print("\nEjercicio 22: Interés Compuesto")
while Mozuca3_año_actual <= Mozuca2_años:
    Mozuca_capital *= (1 + Mozuca1_tasa)
    print(f"Año {Mozuca3_año_actual}: Capital Mozuca = {Mozuca_capital:.2f}")
    Mozuca3_año_actual += 1