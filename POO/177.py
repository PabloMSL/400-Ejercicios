class Mozuca177_Cliente:
    def _init_(self, Mozuca_id):
        self._Mozuca_id = Mozuca_id
        self._Mozuca1_es_vip = False

    @property
    def es_vip(self): return self._Mozuca1_es_vip

    @es_vip.setter
    def es_vip(self, Mozuca2_valor):
        if Mozuca2_valor is True:
            self._Mozuca1_es_vip = True
            print(f"¡Cliente {self._Mozuca_id} ascendido a VIP!")
        else:
            self._Mozuca1_es_vip = False

# Objeto y Uso
Mozuca3_c = Mozuca177_Cliente(101)
Mozuca3_c.es_vip = True
print(f"177. Setter con lógica de negocio: VIP={Mozuca3_c.es_vip}")