class Mozuca106_Config:
    Mozuca_VERSION = "1.0"

    @classmethod
    def Mozuca_get_version(cls):
        # Accede al atributo de clase usando 'cls'
        return cls.Mozuca_VERSION

# Objeto y Uso
Mozuca1_v = Mozuca106_Config.Mozuca_get_version()
print(f"106. Método de Clase: {Mozuca1_v}")