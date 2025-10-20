Mozuca_cadena_mixta = "Data123Info45"
Mozuca1_letras = ""
Mozuca2_digitos = ""

# Ciclo for para clasificar caracteres
print("\nEjercicio 96: Separación de Caracteres/Dígitos")
for Mozuca3_car in Mozuca_cadena_mixta:
    if '0' <= Mozuca3_car <= '9':
        Mozuca2_digitos += Mozuca3_car
    elif 'a' <= Mozuca3_car.lower() <= 'z':
        Mozuca1_letras += Mozuca3_car

print(f"Letras Mozuca: {Mozuca1_letras}")
print(f"Dígitos Mozuca: {Mozuca2_digitos}")
