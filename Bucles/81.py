Mozuca_datos = [10, 20, 30, 40, 50]
Mozuca1_inicio_idx = 1
Mozuca2_fin_idx = 4 # Detiene antes de 40 (índice 4)
Mozuca3_suma_parcial = 0

# Ciclo for para sumar elementos en un rango de índices (20, 30, 40)
print("\nEjercicio 81: Suma por Rango de Índice")
for Mozuca4_i in range(Mozuca1_inicio_idx, Mozuca2_fin_idx):
    Mozuca3_suma_parcial += Mozuca_datos[Mozuca4_i]
print(f"Suma parcial Mozuca: {Mozuca3_suma_parcial}") # 20 + 30 + 40 = 90