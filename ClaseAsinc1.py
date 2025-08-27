class Estudiante:
    def __init__(self, nombre, carrera, carnet):
        self.nombre = nombre
        self.carrera = carrera
        self.carnet = carnet

nombre = input("Ingrese su nombre: ")
carrera = input("Ingrese su carrera: ")
carnet = input("Ingrese su carnet: ")

estudiante = Estudiante(nombre, carrera, carnet)


print(f"""
      DATOS DEL ESTUDIANTE: \n\n
      Nombre: {estudiante.nombre} \n
      Edad: {estudiante.carrera} \n
      Carnet: {estudiante.carnet} \n)
      """)
