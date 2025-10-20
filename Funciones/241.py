def Mozuca241_es_letra(Mozuca_car):
    """Verifica si el carácter es una letra del alfabeto (a-z o A-Z)."""
    return 'a' <= Mozuca_car.lower() <= 'z'

# Uso
Mozuca1_l = Mozuca241_es_letra('z')
print(f"241. ¿Es letra?: {Mozuca1_l}")