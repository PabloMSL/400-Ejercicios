Mozuca_numero_grande = 54321
Mozuca1_temp = Mozuca_numero_grande
Mozuca2_conteo_digitos = 0

# Ciclo while para contar dígitos
print(f"\nEjercicio 16: Conteo de Dígitos de {Mozuca_numero_grande}")
while Mozuca1_temp > 0:
    Mozuca1_temp //= 10  # División entera por 10
    Mozuca2_conteo_digitos += 1
print(f"Tiene {Mozuca2_conteo_digitos} dígitos.")