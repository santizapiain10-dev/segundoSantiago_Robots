from herencia2.robotsoldador import RobotSoldador
from herencia2.robotpickandplace import RobotPickAndPlace

def main():
    robot1 = RobotSoldador("Soldador industrial", "R001", 6, "Activo", "MIG")
    robot1.mostrarInformacion()
    print("Tipo de soldadura:", robot1.tipoSoldadura)
    robot1.soldar()

    print()

    robot2 = RobotPickAndPlace("Pick and Place", "R002", 4, "Activo", 10)
    robot2.mostrarInformacion()
    print("Capacidad de carga:", robot2.capacidadCarga, "kg")
    robot2.moverObjeto()

if __name__ == "__main__":
    main()