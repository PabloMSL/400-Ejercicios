Mozuca_base_calc = 5
Mozuca1_exp_calc = 3
Mozuca2_resultado = 1
Mozuca3_i = 0

# Ciclo while para calcular 5^3 = 125
print(f"\nEjercicio 78: Exponente ({Mozuca_base_calc}^{Mozuca1_exp_calc})")
while Mozuca3_i < Mozuca1_exp_calc:
    Mozuca2_resultado *= Mozuca_base_calc
    Mozuca3_i += 1
print(f"Resultado Mozuca: {Mozuca2_resultado}")