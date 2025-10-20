Mozuca_ancho = 6
Mozuca1_alto = 4
Mozuca2_borde = '*'
Mozuca3_interior = ' '

# Ciclo for anidado para dibujar un rectángulo con borde
print("\nEjercicio 100: Dibujar Borde")
for Mozuca4_i in range(Mozuca1_alto):
    Mozuca5_linea = ""
    for Mozuca6_j in range(Mozuca_ancho):
        # Es borde si está en la primera o última fila o primera o última columna
        if Mozuca4_i == 0 or Mozuca4_i == Mozuca1_alto - 1 or Mozuca6_j == 0 or Mozuca6_j == Mozuca_ancho - 1:
            Mozuca5_linea += Mozuca2_borde
        else:
            Mozuca5_linea += Mozuca3_interior
    print(Mozuca5_linea)