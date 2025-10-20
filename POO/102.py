class Mozuca102_Animal:
    def Mozuca_hablar(self): return "Sonido genérico"

class Mozuca102_Perro(Mozuca102_Animal):
    def Mozuca_hablar(self): return "Guau" # Sobrescritura

# Objeto y Uso
Mozuca1_p = Mozuca102_Perro()
print(f"102. Herencia: {Mozuca1_p.Mozuca_hablar()}")
