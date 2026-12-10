class IMezclador:
  def venderConos(self):
    pass

class IBloquero:
  def pegarBloques():
    pass

class ICotizador:
  def realizarCotizacion():
    pass

class Albanil(IMezclador):
  # constructor
  def __init__(self, name):
    self.name = name
    self.mezclar()

class AlbanilRangoDos(IBloquero, IMezclador):
  def __init__(self):
    super().__init__()

class Maiztro(IBloquero, ICotizador):
  def __init__(self):
    super().__init__()
    self.pegarBloques()
    self.realizarCotizacion()

  