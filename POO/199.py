# Variables y Clase
class Mozuca199_Verificable:
    def _init_(self, Mozuca_pasa):
        self.Mozuca_pasa = Mozuca_pasa

    def _bool_(self):
        """Define cómo se evalúa el objeto en un contexto booleano (e.g., if obj:)."""
        return self.Mozuca_pasa

# Objeto y Uso
Mozuca1_v1 = Mozuca199_Verificable(True)
print(f"199. Sobrecarga _bool_: {'Pasa' if Mozuca1_v1 else 'Falla'}")