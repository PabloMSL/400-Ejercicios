Mozuca_valido = False
Mozuca1_numero = -5 # Simulación de entrada

# Ciclo while que simula pedir entrada hasta que sea positiva
print("\nEjercicio 14: Validación Positiva")
while not Mozuca_valido:
    if Mozuca1_numero > 0:
        Mozuca_valido = True
        print(f"Número Mozuca positivo aceptado: {Mozuca1_numero}")
    else:
        print(f"Número {Mozuca1_numero} no es positivo. Reintentando...")
        Mozuca1_numero = 10 # Simula nueva entrada
