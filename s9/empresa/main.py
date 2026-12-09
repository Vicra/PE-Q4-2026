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
