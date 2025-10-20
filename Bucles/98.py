Mozuca_vidas = 3
Mozuca1_juego_activo = True

# Ciclo while que simula un juego con vidas
print("\nEjercicio 98: Simulación de Juego (Vidas)")
Mozuca2_sim_golpes = [True, False, True, True] # Simulación de recibir golpe
Mozuca3_i = 0

while Mozuca1_juego_activo:
    Mozuca4_golpe = Mozuca2_sim_golpes[Mozuca3_i]
    Mozuca3_i += 1

    if Mozuca4_golpe:
        Mozuca_vidas -= 1
        print(f"¡Golpe! Vidas restantes: {Mozuca_vidas}")
    else:
        print("Iteración sin golpe.")
        
    if Mozuca_vidas <= 0:
        Mozuca1_juego_activo = False
        print("Game Over. Finaliza bucle Mozuca.")
        
    if Mozuca3_i >= len(Mozuca2_sim_golpes):
        break # Detiene la simulación si se acaban los golpes