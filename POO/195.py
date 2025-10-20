class Mozuca195_Normalizador:
    def _setattr_(self, name, value):
        # Sobreescribe la asignación para normalizar automáticamente
        if name == 'Mozuca_dato':
            value = str(value).upper() # Convierte a mayúsculas
        super()._setattr_(name, value)

# Objeto y Uso
Mozuca1_n = Mozuca195_Normalizador()
Mozuca1_n.Mozuca_dato = "cadena_original"
print(f"195. Sobrecarga _setattr_: {Mozuca1_n.Mozuca_dato}")