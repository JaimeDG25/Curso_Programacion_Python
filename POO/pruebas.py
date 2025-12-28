class Prueba():
    def __init__(self,usuario,juego):
        self.user=usuario
        self.game=juego
    
    def Modo_de_juego(self):
        return print(f"El usuario: {self.user}\nEstá jugando: {self.game}")

steam=Prueba("Miguelito_el_mascapito","Lefsito")
steam.Modo_de_juego()