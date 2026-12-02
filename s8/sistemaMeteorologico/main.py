from utils import obtenerEntero
from mediciones import agregarMedicion, mostrarMediciones

meteoreologia = {
  "San Pedro Sula": {
    "temperatura": 30,
    "unidadTemperatura": "C",
    "humedad": 50
  },
  "Madrid": {
    "temperatura": 2,
    "unidadTemperatura": "C",
    "humedad": 50
  }
}

option = -1
while(option!=0):
  print("====MENU===")
  print("1. Registrar medicion")
  print("2. Mostrar mediciones")
  print("0. SALIR")

  option = obtenerEntero("Ingrese una opcion: ")

  match option:
    case 1:
      agregarMedicion(meteoreologia)
    case 2:
      mostrarMediciones(meteoreologia)

# Instrucciones crear el siguiente menu
# 1. Registrar medicion
  # solicita ciudad, unidad (F o C), temperatura  y nivel de humedad
  # validar la temperatura (max: 56,7 C min:-89,2 C)
  # validar la temperatura (max: 134,1 °F C min:-128,6 °F C)
  # humedad 0-100%

# 2. Mostrar todas las mediciones (solicita en que unidad quiere ver si F o C)
# 3. Buscar mediciones por ciudad
# 4. Generar reporte general (temperatura promedio en una cantidad n de ciudades)
# 5. Eliminar medicion

# REQUERIMIENTOS: usar paquetes y funciones (mediciones, reportes, utils)