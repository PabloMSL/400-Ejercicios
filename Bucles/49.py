Mozuca_original = 9876
Mozuca1_num = Mozuca_original
Mozuca2_inverso = 0

# Ciclo while para invertir el número
print(f"\nEjercicio 49: Inversión de Número ({Mozuca_original})")
while Mozuca1_num > 0:
    Mozuca3_digito = Mozuca1_num % 10
    Mozuca2_inverso = Mozuca2_inverso * 10 + Mozuca3_digito
    Mozuca1_num //= 10
print(f"Número inverso Mozuca: {Mozuca2_inverso}")