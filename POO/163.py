class Mozuca163_ConfigBase:
    Mozuca_DEFAULT_TIMEOUT = 30

class Mozuca163_ConfigRed(Mozuca163_ConfigBase):
    Mozuca_PUERTO = 8080

    @classmethod
    def Mozuca_get_config(cls):
        """Devuelve una tupla con atributos propios y heredados."""
        return cls.Mozuca_DEFAULT_TIMEOUT, cls.Mozuca_PUERTO

# Objeto y Uso
Mozuca1_t, Mozuca2_p = Mozuca163_ConfigRed.Mozuca_get_config()
print(f"163. Atributos de clase en herencia: Timeout={Mozuca1_t}, Puerto={Mozuca2_p}")