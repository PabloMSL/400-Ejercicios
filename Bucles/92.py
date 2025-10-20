Mozuca_temperaturas = [25.5, 28.1, 23.9, 30.2, 27.7]
Mozuca1_maximo = Mozuca_temperaturas[0]

# Ciclo for para encontrar el valor máximo
print("\nEjercicio 92: Máximo en Flotantes")
for Mozuca2_temp in Mozuca_temperaturas[1:]:
    if Mozuca2_temp > Mozuca1_maximo:
        Mozuca1_maximo = Mozuca2_temp
print(f"La temperatura máxima Mozuca es: {Mozuca1_maximo}")