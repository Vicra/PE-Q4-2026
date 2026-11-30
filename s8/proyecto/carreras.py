# opcion 1: pasar este diccionario para aca
# carreras = {
#   "I1": "Sistemas",
#   "I2": "Meca"
# }

def mostrar_carreras(carreras):
  print("CARRERAS")
  for key, value in carreras.items():
    print(key, value)

def agregar_carrera():
  name = input("Ingrese carrera")
  