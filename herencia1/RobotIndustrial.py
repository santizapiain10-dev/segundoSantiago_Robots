class RobotIndustrial:
    def __init__(self, nombre, codigo, numeroEjes, estado):
        self.nombre = nombre
        self.codigo = codigo
        self.numeroEjes = numeroEjes
        self.estado = estado

    def iniciar(self):
        self.estado = "Activo"
        print("El robot ha iniciado")

    def detener(self):
        self.estado = "Inactivo"
        print("El robot se ha detenido")

    def mostrarInformacion(self):
        print("Robot:", self.nombre)
        print("Código:", self.codigo)
        print("Número de ejes:", self.numeroEjes)
        print("Estado:", self.estado)