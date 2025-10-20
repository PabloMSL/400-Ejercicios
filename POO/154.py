class Mozuca154_Usuario:
    def _init_(self, Mozuca_nombre, Mozuca1_rol):
        self.Mozuca_nombre = Mozuca_nombre
        self.Mozuca1_rol = Mozuca1_rol

    @classmethod
    def Mozuca_crear_invitado(cls):
        """Método de clase que actúa como constructor alternativo para invitados."""
        return cls("Invitado", "LECTURA")

# Objeto y Uso
Mozuca1_i = Mozuca154_Usuario.Mozuca_crear_invitado()
print(f"154. Constructor por defecto: Rol de {Mozuca1_i.Mozuca_nombre} es {Mozuca1_i.Mozuca1_rol}")