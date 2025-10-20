class Mozuca133_Alerta:
    def _init_(self, Mozuca_mensajes=[]):  # ¡Malo! Lista mutable por defecto
        # Se usará self.Mozuca_mensajes = Mozuca_mensajes[:] para evitar el problema
        self.Mozuca_mensajes = Mozuca_mensajes if Mozuca_mensajes is not None else []
        
    def Mozuca_agregar(self, Mozuca1_msg):
        self.Mozuca_mensajes.append(Mozuca1_msg)
        return self.Mozuca_mensajes

# Objeto y Uso
Mozuca2_a1 = Mozuca133_Alerta() # Se inicializa con []
Mozuca3_a2 = Mozuca133_Alerta() # Se inicializa con [] (buena práctica usada arriba)
Mozuca2_a1.Mozuca_agregar("A")
print(f"133. Atributo mutable: {Mozuca3_a2.Mozuca_agregar('B')}")