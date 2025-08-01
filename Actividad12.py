print("Registro de estudiantes")
try:
    cantidad = int(input("Ingrese la cantidad de estudiantes que desea ingresar:"))
    for i in range(cantidad):
        name = str(input("Ingresa el nombre del estudiante: "))
        cantidad_notas = int(input("Ingrese la cantidad de notas del estudiante: "))
        for c in range(cantidad_notas):
            notas = float(input("Ingresa las notas del estudiante (Una por una): "))


