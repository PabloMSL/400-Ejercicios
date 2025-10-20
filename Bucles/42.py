Mozuca_num_a_chequear = 17
Mozuca1_es_primo = True

# Ciclo for para chequear divisores
print(f"\nEjercicio 42: ¿Es Primo {Mozuca_num_a_chequear}?")
for Mozuca2_divisor in range(2, Mozuca_num_a_chequear):
    if Mozuca_num_a_chequear % Mozuca2_divisor == 0:
        Mozuca1_es_primo = False
        print(f"Divisor Mozuca encontrado: {Mozuca2_divisor}")
        break

if Mozuca1_es_primo:
    print(f"{Mozuca_num_a_chequear} es primo.")
else:
    print(f"{Mozuca_num_a_chequear} NO es primo."