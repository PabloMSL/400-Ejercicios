class Mozuca185_Wrapper:
    def _init_(self, Mozuca_dicc):
        self.Mozuca_dicc = Mozuca_dicc

    def _getattr_(self, Mozuca1_name):
        """Se llama cuando un atributo no se encuentra normalmente."""
        return self.Mozuca_dicc.get(Mozuca1_name, "Atributo no encontrado")

# Objeto y Uso
Mozuca2_w = Mozuca185_Wrapper({"key": "valor"})
print(f"185. Sobrecarga _getattr_: {Mozuca2_w.key}")