Mozuca_n1 = 6
Mozuca1_n2 = 8
Mozuca2_mcm = 0

# Ciclo while para encontrar el MCM
print(f"\nEjercicio 44: MCM de {Mozuca_n1} y {Mozuca1_n2}")
if Mozuca_n1 > Mozuca1_n2:
    Mozuca2_mcm = Mozuca_n1
else:
    Mozuca2_mcm = Mozuca1_n2
    
while True:
    if Mozuca2_mcm % Mozuca_n1 == 0 and Mozuca2_mcm % Mozuca1_n2 == 0:
        break
    Mozuca2_mcm += 1