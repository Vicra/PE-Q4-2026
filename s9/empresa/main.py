# clase padre
class Employee:
  ihss = 250
  rap = 100
  # constructor
  def __init__(self, name, wage):
    self.name = name
    self.wage = wage

  def calculateSalary(self):
    return self.wage - self.ihss - self.rap

# clase hijo
class SalesPerson(Employee):
  def __init__(self, name, wage, comission):
    super().__init__(name, wage)
    self.comission = comission
    self.allowance = 0

  def calculateSalary(self):
    return self.wage - self.ihss - self.rap + self.comission + self.allowance

  def addAllowance(self, allowance):
    self.allowance = allowance

class HourlyEmployee(Employee):
  def __init__(self, name, wage, extraTimeHrs, extraTimeRate):
    super().__init__(name, wage)
    self.extraTimeHrs = extraTimeHrs
    self.extraTimeRate = extraTimeRate

  def calculateSalary(self):
    return self.wage + (self.extraTimeHrs * self.extraTimeRate)

employees = [
  Employee("Victor", 12000),
  Employee("Ricardo", 13000),
  SalesPerson("James", 40000, 5000),
  SalesPerson("Juan", 40000, 5000),
  HourlyEmployee("Ana", 35000, 15, 300)
]

print("\n====EMPLEADOS====")
for i in range(len(employees)):
  # if(isinstance(employees[i], SalesPerson)):
  #   employees[i].addAllowance(3000)

  if type(employees[i]) == SalesPerson:
    employees[i].addAllowance(3000)

  print(f"El salario de {employees[i].name} es: {employees[i].calculateSalary()}")
print("")


def mostrarEmpleados():
  print("\n====EMPLEADOS====")
  for i in range(len(employees)):
    print(f"El salario de {employees[i].name} es: {employees[i].calculateSalary()}")
  print("")

def agregarEmpleado():
  print("=====AGREGAR EMPLEADO=====")
  name = input("Ingrese el nombre del empleado:")
  wage = float(input("Ingrese el salario base: "))
  employeeType = 0
  print("===Tipos de Empleados===")
  print("1. Staff")
  print("2. Vendedor")
  print("3. Empleado por hora")
  employeeType = int(input("Ingrese una opcion: "))

  match employeeType:
    case 1:
      pass
    case 2:
      commission = float(input("Ingrese la comision:"))
      employees.append(SalesPerson(name, wage, commission))
    case 3:
      hrsWorked = int(input("Ingrese la cantidad de hrs extra que trabajo:"))

      hrRate = float(input("Ingrese cuanto cobra la hora extra:"))

      employees.append(HourlyEmployee(name, wage, hrsWorked, hrRate))

option = -1
while(option !=0):
  print("=====MENU====")
  print("1. Ver Empleados")
  print("2. Agregar Empleado")
  print("3. Buscar Empleado")

  option = int(input("Ingrese una opcion:"))

  match option:
    case 1:
      mostrarEmpleados()
    case 2:
      agregarEmpleado()