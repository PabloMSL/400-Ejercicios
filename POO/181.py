class Mozuca181_Reportero:
    def Mozuca_reportar(self): return "Reportando..."
class Mozuca181_Loggeador:
    def Mozuca_loggear(self): return "Loggeando..."

class Mozuca181_Sistema(Mozuca181_Reportero, Mozuca181_Loggeador):
    def Mozuca_ejecutar(self):
        return f"{self.Mozuca_loggear()} y {self.Mozuca_reportar()}"

# Objeto y Uso
Mozuca1_s = Mozuca181_Sistema()
print(f"181. Herencia Múltiple y métodos mutuos: {Mozuca1_s.Mozuca_ejecutar()}")
