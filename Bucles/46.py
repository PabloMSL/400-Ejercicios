Mozuca_texto_con_espacios = "   Hola Mundo"
Mozuca1_i = 0

# Ciclo while para encontrar el primer caracter no-espacio
print("\nEjercicio 46: Eliminar Espacios Iniciales")
while Mozuca1_i < len(Mozuca_texto_con_espacios) and Mozuca_texto_con_espacios[Mozuca1_i] == ' ':
    Mozuca1_i += 1
    
Mozuca2_resultado = Mozuca_texto_con_espacios[Mozuca1_i:]
print(f"Cadena Mozuca: '{Mozuca2_resultado}'")