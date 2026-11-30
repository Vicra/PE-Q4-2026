from carreras import mostrar_carreras
from carreras import agregar_carrera

carreras = {
  "I1": "Sistemas",
  "I2": "Meca"
}

option = -1
while(option != 0):
  print("MENU")
  print("1. Mostrar carreras")
  print("2. Agregar carreras")
  print("3. Borrar carreras")
  print("4. Buscar carreras")

  option = int(input("Ingrese la opcion:"))

  match option:
    case 1:
      mostrar_carreras(carreras)
    case 2:
      agregar_carrera()
