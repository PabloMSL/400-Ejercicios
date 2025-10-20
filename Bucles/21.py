Mozuca_frase_espacios = "Hola  Mundo  Python"
Mozuca1_frase_sin_espacios = ""

# Ciclo for para construir una cadena sin espacios
print("\nEjercicio 21: Eliminar Espacios")
for Mozuca2_caracter in Mozuca_frase_espacios:
    if Mozuca2_caracter != ' ':
        Mozuca1_frase_sin_espacios += Mozuca2_caracter
print(f"Sin espacios: {Mozuca1_frase_sin_espacios}")
