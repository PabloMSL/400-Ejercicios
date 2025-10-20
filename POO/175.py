class Mozuca175_Config:
    def _init_(self):
        self.Mozuca_base_version = 1.0

class Mozuca175_App(Mozuca175_Config):
    def _init_(self, Mozuca_nombre):
        super()._init_()
        self.Mozuca_nombre = Mozuca_nombre

    def Mozuca_get_version(self):
        return super().Mozuca_base_version

# Objeto y Uso
Mozuca1_a = Mozuca175_App("Editor")
print(f"175. super() para atributo: Versión: {Mozuca1_a.Mozuca_get_version()}")