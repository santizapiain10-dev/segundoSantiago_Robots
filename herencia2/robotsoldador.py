from herencia1.RobotIndustrial import RobotIndustrial

class RobotSoldador(RobotIndustrial):
    def __init__(self, nombre, codigo, numeroEjes, estado, tipoSoldadura):
        super().__init__(nombre, codigo, numeroEjes, estado)
        self.tipoSoldadura = tipoSoldadura

    def soldar(self):
        print("El robot está realizando soldadura")

    def mostrarInformacion(self):
        super().mostrarInformacion()
        print("Tipo de soldadura:", self.tipoSoldadura)