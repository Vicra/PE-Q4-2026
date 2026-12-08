class Animal:
  name=""
  gender=""
  species=""
  breed=""

  # constuctor
  def __init__(self):
    pass

  def makeSound(self):
    print("Making sound...")

class Dog(Animal):
  def __init__(self):
    super().__init__()

  def makeSound(self):
    print("Guau")

class Cat(Animal):
  def __init__(self):
    super().__init__()

  def makeSound(self):
      print("Miau")

perro1 = Dog()
gato1 = Cat()
perro1.makeSound()
gato1.makeSound()