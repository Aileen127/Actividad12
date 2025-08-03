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
                nota = int(input("Ingresa las notas del estudiante (Una por una): "))
                notas.append(nota)
                print("La nota ha sido agregada correctamente")

            for i in notas:
                promedio = sum(notas) / len(notas)
                for n in estudiantes:
                    print(f"El estudiante {n} tiene el promedio de {promedio}")
        break
    except ZeroDivisionError:
        print("No se puede dividir dentro de 0, intente de nuevo.")

    except ValueError:
        print("Ha ingresado un dato incorrectamente, intentate de nuevo.")

    except TypeError:
        print("Operación inválida, intente de nuevo.")

    except Exception as e:
        print("Error detectado, intente de nuevo")
