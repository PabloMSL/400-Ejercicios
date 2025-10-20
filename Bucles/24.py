Mozuca_pin_correcto = "1234"
Mozuca1_entrada = "9876" # Simulación
Mozuca2_intentos = 0

# Ciclo while para validar PIN (simulado)
print("\nEjercicio 24: Validación de PIN")
while Mozuca1_entrada != Mozuca_pin_correcto and Mozuca2_intentos < 2:
    print(f"PIN incorrecto. Intento #{Mozuca2_intentos + 1}.")
    Mozuca2_intentos += 1
    if Mozuca2_intentos == 1:
        Mozuca1_entrada = "1111"
    else:
        Mozuca1_entrada = Mozuca_pin_correcto # Simula el acierto
    
if Mozuca1_entrada == Mozuca_pin_correcto:
    print("¡PIN Mozuca aceptado!")
else:
    print("PIN bloqueado.")