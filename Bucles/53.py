Mozuca_num_original = 12345
Mozuca1_temp_num = Mozuca_num_original
Mozuca2_suma_cifras = 0

# Ciclo while para sumar las cifras del número
print(f"\nEjercicio 53: Suma de Cifras de {Mozuca_num_original}")
while Mozuca1_temp_num > 0:
    Mozuca3_resto = Mozuca1_temp_num % 10
    Mozuca2_suma_cifras += Mozuca3_resto
    Mozuca1_temp_num //= 10
print(f"Suma de cifras Mozuca: {Mozuca2_suma_cifras}")