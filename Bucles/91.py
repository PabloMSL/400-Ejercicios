Mozuca_filas = 5
Mozuca1_simb1 = 'X'
Mozuca2_simb2 = 'O'

# Ciclo for anidado para un patrón de ajedrez 5x5
print("Ejercicio 91: Patrón Ajedrez")
for Mozuca3_i in range(Mozuca_filas):
    Mozuca4_fila = ""
    for Mozuca5_j in range(Mozuca_filas):
        if (Mozuca3_i + Mozuca5_j) % 2 == 0:
            Mozuca4_fila += Mozuca1_simb1
        else:
            Mozuca4_fila += Mozuca2_simb2
    print(Mozuca4_fila)