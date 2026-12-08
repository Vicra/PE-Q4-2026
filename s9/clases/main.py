class Dog:
  # atributos con valor por defecto
  species="Caninus"

  # constructor
  def __init__(self, _name, _breed, _gender = "M"):
    self.name = _name
    self.breed = _breed
    self.gender = _gender

  def bark(self):
    print(f"[{self.gender}] {self.name} dice: 'Guau'!")

  def sit(self):
    if(self.gender == "F"):
      print(f"{self.name} is sitting...")
    else:
      print(f"{self.name} did not sit down...")

# instanciacion llama a la funcion __init__
perro1 = Dog("Mocca", "Bichon Terrier", "F")
perro2 = Dog("Canela", "Coquer Spaniel")
perro3 = Dog("Poki", "Bichon Terrier", "F")

perros = [perro1, perro2, perro3]

for i in range(0, len(perros)):
  perros[i].bark()
  perros[i].sit()