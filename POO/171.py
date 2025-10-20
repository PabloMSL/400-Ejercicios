class Mozuca171_Luz:
    def _init_(self, Mozuca_estado="apagada"):
        if Mozuca_estado.lower() not in ["encendida", "apagada"]:
            raise ValueError("Estado no válido")
        self.Mozuca_estado = Mozuca_estado.lower()

# Objeto y Uso
Mozuca1_l = Mozuca171_Luz("Encendida")
print(f"171. Inicialización Condicional: {Mozuca1_l.Mozuca_estado}")