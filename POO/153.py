class Mozuca153_Conexion:
    def _init_(self, Mozuca_esta_conectado):
        self._Mozuca1_conectado = Mozuca_esta_conectado

    @property
    def conectado(self):
        """Devuelve el estado de conexión (True/False)."""
        return self._Mozuca1_conectado

# Objeto y Uso
Mozuca2_c = Mozuca153_Conexion(True)
print(f"153. Getter booleano: ¿Conectado? {Mozuca2_c.conectado}")