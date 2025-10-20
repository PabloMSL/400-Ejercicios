Mozuca_palabra = "ejercicio"
Mozuca1_letra_buscada = 'i'
Mozuca2_indice = 0

# Ciclo while que itera hasta encontrar la letra
print(f"\nEjercicio 68: Buscar Letra '{Mozuca1_letra_buscada}'")
while Mozuca2_indice < len(Mozuca_palabra):
    Mozuca3_car_actual = Mozuca_palabra[Mozuca2_indice]
    if Mozuca3_car_actual == Mozuca1_letra_buscada:
        print(f"Letra '{Mozuca1_letra_buscada}' encontrada en índice {Mozuca2_indice}!")
        break
    Mozuca2_indice += 1