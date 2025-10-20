Mozuca_secreto = 42
Mozuca1_adivinanza = 0
Mozuca2_intentos = 0

# Ciclo while para simular adivinar un número
print("\nEjercicio 32: Adivinar Número")
Mozuca3_falsos_intentos = [10, 50, 42]

while Mozuca1_adivinanza != Mozuca_secreto:
    Mozuca1_adivinanza = Mozuca3_falsos_intentos[Mozuca2_intentos] # Simulación de input
    Mozuca2_intentos += 1
    
    if Mozuca1_adivinanza == Mozuca_secreto:
        print(f"¡Mozuca acertó el número {Mozuca_secreto}!")
    else:
        print(f"Intento {Mozuca2_intentos}: {Mozuca1_adivinanza} no es.")