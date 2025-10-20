Mozuca_precios = {"manzana": 1.5, "banana": 0.5, "uva": 3.0}
Mozuca1_total_costo = 0.0

# Ciclo for para sumar los valores (precios)
print("\nEjercicio 41: Suma de Valores Diccionario")
for Mozuca2_precio in Mozuca_precios.values():
    Mozuca1_total_costo += Mozuca2_precio
print(f"Costo total Mozuca: {Mozuca1_total_costo:.2f}")