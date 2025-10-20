class Mozuca137_Volador:
    def Mozuca_volar(self): return "Volando"
class Mozuca137_Terrestre:
    def Mozuca_caminar(self): return "Caminando"

class Mozuca137_Criatura(Mozuca137_Volador, Mozuca137_Terrestre):
    pass # Hereda ambos métodos

# Objeto y Uso
Mozuca1_c = Mozuca137_Criatura()
print(f"137. Herencia Múltiple: {Mozuca1_c.Mozuca_volar()} y {Mozuca1_c.Mozuca_caminar()}")