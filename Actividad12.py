print("Registro de estudiantes")
notas = []
estudiantes = []
while True:
    try:
        cantidad = int(input("Ingrese la cantidad de estudiantes que desea ingresar:"))
        for i in range(cantidad):
            name = str(input("Ingresa el nombre del estudiante: "))
            estudiantes.append(name)
            cantidad_notas = int(input("Ingrese la cantidad de notas del estudiante: "))
            for c in range(cantidad_notas):
                nota = float(input("Ingresa las notas del estudiante (Una por una): "))
                notas.append(nota)
                print("La nota ha sido agregadda correctamente")

        promedio = sum(notas) / len(notas)
        print(promedio)
        print(f"El estudiante {name} tiene el promedio de {promedio}")
        break
    except Exception as e:
        print("Error detectaddo, intente de nuevo")
