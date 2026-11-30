from matplotlib import pyplot as plt

xvalues = ["LUNES", "MARTES", "MIERCOLES", "JUEVES", "VIERNES", "SAB", "DOM"] # dias de la semana
yvalues = [10.5, 13.2, 13.1, 17.7, 14.3, 12.3, 15]

plt.plot(xvalues, yvalues)

plt.bar(xvalues, yvalues, color="pink")

plt.xlabel("DIAS DE LA SEMANA", color="blue")

plt.ylabel("VENTAS EN DOLARES")

plt.title("VENTAS SEMANALES DE EMPLEADO: Dr. Doom", color="orange", fontweight="bold", fontstyle="oblique")

plt.show()