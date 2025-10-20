class Mozuca122_Base:
    def _init_(self, Mozuca_id):
        self.Mozuca_id = Mozuca_id
        self.Mozuca1_tipo = "Base"

class Mozuca122_Derivada(Mozuca122_Base):
    def _init_(self, Mozuca_id, Mozuca2_extra):
        super()._init_(Mozuca_id) # Llama al constructor de la base
        self.Mozuca2_extra = Mozuca2_extra

# Objeto y Uso
Mozuca3_d = Mozuca122_Derivada(1, "Data")
print(f"122. Uso de super(): ID={Mozuca3_d.Mozuca_id}, Tipo={Mozuca3_d.Mozuca1_tipo}")