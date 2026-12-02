from utils import obtenerTexto
from utils import obtenerDecimal
from utils import esTemperaturaValida

def mostrarMediciones():
  print("")

def agregarMedicion():
  print("====AGREGAR MEDICION (C o F)====")
  ciudad = obtenerTexto("Ingrese la ciudad")

  unidad = "K"
  while unidad != "C" and unidad != "F":
    unidad = obtenerTexto("Ingrese C o F")
    if unidad != "C" and unidad != "F":
      print("ERROR: Ingrese C o F")

  temperatura = obtenerDecimal("Ingrese la temperatura")

  min = -89.2
  max = 56.7
  if unidad == "F":
    min = -128.6
    max = 134.1
  while esTemperaturaValida(temperatura, min, max) == False:
    # entra aca cuando la temperatura esta mala
    temperatura = obtenerDecimal("Ingrese la temperatura")
    if not esTemperaturaValida(temperatura, min, max):
      print("Temperatura esta fuera de los rangos")


def buscarMedicion():
  print("B")

def eliminarMedicion():
  print("E")