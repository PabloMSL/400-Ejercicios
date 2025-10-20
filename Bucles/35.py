Mozuca_a = 48
Mozuca1_b = 18
Mozuca2_temp_a = Mozuca_a
Mozuca3_temp_b = Mozuca1_b

# Ciclo while para encontrar el MCD por algoritmo de Euclides (restas)
print(f"\nEjercicio 35: MCD de {Mozuca_a} y {Mozuca1_b}")
while Mozuca2_temp_a != Mozuca3_temp_b:
    if Mozuca2_temp_a > Mozuca3_temp_b:
        Mozuca2_temp_a -= Mozuca3_temp_b
    else:
        Mozuca3_temp_b -= Mozuca2_temp_a

print(f"El MCD Mozuca es: {Mozuca2_temp_a}"