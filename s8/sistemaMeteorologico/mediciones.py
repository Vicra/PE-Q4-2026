from utils import obtenerTexto
from utils import obtenerDecimal
from utils import obtenerEntero
from utils import estaDentroDelRango, c_to_f

def mostrarMediciones(meteoreologia):
  print("=====MEDICIONES====")
  for key, value in meteoreologia.items():
    temp = value["temperatura"]
    if value["unidadTemperatura"] == "C":
      temp = c_to_f(temp)
    print(f"{key}: {temp}F - Hum:{value["humedad"]}%")

def agregarMedicion(meteoreologia):
  print("====AGREGAR MEDICION (C o F)====")
  ciudad = obtenerTexto("Ingrese la ciudad: ")

  unidad = "K"
  while unidad != "C" and unidad != "F":
    unidad = obtenerTexto("Ingrese C o F: ")
    if unidad != "C" and unidad != "F":
      print("ERROR: Ingrese C o F ")

  # valor por defecto (fuera de rango) para que el while se ejectue al menos una vez
  temperatura = -200
  humedad = -1
  min = -89.2
  max = 56.7
  if unidad == "F":
    min = -128.6
    max = 134.1
  while estaDentroDelRango(temperatura, min, max) == False:
    # entra aca cuando la temperatura esta mala
    temperatura = obtenerDecimal("Ingrese la temperatura:")
    if not estaDentroDelRango(temperatura, min, max):
      print("\nERROR: Temperatura esta fuera de los rangos")

  while estaDentroDelRango(humedad, 0, 100) == False:
      humedad = obtenerEntero("Ingrese la humedad:")
      if not estaDentroDelRango(humedad, 0, 100):
        print("\nERROR: Humedad esta fuera de los rangos")

  meteoreologia[ciudad] = {
    "temperatura": temperatura,
    "unidadTemperatura": unidad,
    "humedad": humedad
  }


def buscarMedicion():
  print("B")

def eliminarMedicion():
  print("E")