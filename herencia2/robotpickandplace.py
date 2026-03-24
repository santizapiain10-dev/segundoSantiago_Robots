from herencia1.RobotIndustrial import RobotIndustrial

class RobotPickAndPlace(RobotIndustrial):
    def __init__(self, nombre, codigo, numeroEjes, estado, capacidadCarga):
        super().__init__(nombre, codigo, numeroEjes, estado)
        self.capacidadCarga = capacidadCarga

    def moverObjeto(self):
        print("El robot está moviendo un objeto")

    def mostrarInformacion(self):
        super().mostrarInformacion()
        print("Capacidad de carga:", self.capacidadCarga, "kg")