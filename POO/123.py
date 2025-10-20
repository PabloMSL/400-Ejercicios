class Mozuca123_Logger:
    _Mozuca_instancia = None

    def _new_(cls):
        # Sobreescribe la creación de la instancia
        if cls._Mozuca_instancia is None:
            cls.Mozuca_instancia = super(Mozuca123_Logger, cls).new_(cls)
            cls.Mozuca1_log = []
        return cls._Mozuca_instancia

# Objeto y Uso
Mozuca2_l1 = Mozuca123_Logger()
Mozuca3_l2 = Mozuca123_Logger() # Devuelve la misma instancia
Mozuca2_l1.Mozuca1_log.append("Evento 1")
print(f"123. Singleton (Simulado): {Mozuca3_l2.Mozuca1_log}")