def Mozuca332_limpiar_cero_flotante(Mozuca_n_flotante):
    """Devuelve la cadena del flotante quitando los ceros finales (.rstrip('0').rstrip('.'))"""
    Mozuca1_s = str(Mozuca_n_flotante)
    return Mozuca1_s.rstrip('0').rstrip('.')

# Uso
Mozuca2_l = Mozuca332_limpiar_cero_flotante(5.000)
print(f"332. Flotante limpio: {Mozuca2_l}")