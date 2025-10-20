Mozuca_frase = "Este Es Un Ejemplo De Mayusculas"
Mozuca1_conteo_mayusculas = 0

# Ciclo for para contar letras mayúsculas
print("\nEjercicio 48: Conteo de Mayúsculas")
for Mozuca2_caracter in Mozuca_frase:
    if 'A' <= Mozuca2_caracter <= 'Z':
        Mozuca1_conteo_mayusculas += 1
print(f"Total de mayúsculas Mozuca: {Mozuca1_conteo_mayusculas}")