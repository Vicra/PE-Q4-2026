def f_to_c(fah):
  return (fah - 32) * (5/9)

def c_to_f(cel):
  return (cel * (9/5)) + 32 

def obtenerEntero(message):
  while(True):
    numero = input(message)
    try:
      int(numero)
    except:
      print("\nERROR: Valor ingresado no es un numero entero")
      continue
    return int(numero)

def obtenerDecimal(message):
  while(True):
    numero = input(message)
    try:
      float(numero)
    except:
      print("\nERROR: Valor ingresado no es un numero real/float")
      continue
    return float(numero)
  
def obtenerTexto(message):
  name = ""
  while(name == ""):
    name = input(message)
    if(name == ""):
      print("\nERROR: El texto no puede ser vacio.")
  return name

def estaDentroDelRango(temp, min, max):
  if temp >= min and temp <= max:
    return True
  else:
    return False