class Mozuca167_ManejadorRecurso:
    def _init_(self, Mozuca_nombre):
        self.Mozuca_nombre = Mozuca_nombre

    def _enter_(self):
        print(f"167. [Enter] Abriendo recurso: {self.Mozuca_nombre}")
        return self # Devuelve el objeto para usarlo con 'as'

    def _exit_(self, exc_type, exc_val, exc_tb):
        print(f"167. [Exit] Cerrando recurso: {self.Mozuca_nombre}")
        # Retorna False para propagar la excepción si existe

# Objeto y Uso
with Mozuca167_ManejadorRecurso("DB_Conn") as Mozuca1_mr:
    print(f"167. Usando recurso {Mozuca1_mr.Mozuca_nombre}")