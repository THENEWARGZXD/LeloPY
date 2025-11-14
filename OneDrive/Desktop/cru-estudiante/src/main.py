from controlador.estudiante_controlador import EstudianteControlador
from servicio.estudiante_servicio import EstudianteServicio

def mostrar_estudiantes():
    estudiantes = EstudianteControlador.listar()
    print("\nID | Nombre | Apellido | Fecha de Nacimiento | DNI")
    print("---------------------------------------------------")
    for estudiante in estudiantes:
        print(f"{estudiante.id}| {estudiante.nombre} | {estudiante.apellido} | {estudiante.fecha_de_nacimiento} | {estudiante.dni}")
        print()

#"for" indica cuantas veces se tiene que repetir, en este caso quiere que se repita la cantidad de estudiantes que haya


def agregar_estudiante():
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    fecha_de_nacimiento = input("Fecha de Nacimiento: ")
    dni = input("DNI: ")

    if not nombre or not apellido or not fecha_de_nacimiento or not dni.isdigit():
        print("Datos invalidos")
    else:
        EstudianteControlador.crear(nombre, apellido, fecha_de_nacimiento, int(dni))
        print("Estudiante agregado.\n")

#linea 21: "if" indica que si no hay nombre, apellido, fecha de nacimiento, o dni, imprima "datos invalidos"
#linea 23: "else" en todo caso de no cumplirse la condicion del if, va a poder crear el estudiante y va a imprimir que se agrego el estudiante 


def borrar_estudiante():
    id_estudiante = input("Ingrese el ID del estudiante a eliminar: ")

    if not id_estudiante.isdigit():
        print("ID inválido.\n")
        return

    eliminado = EstudianteControlador.eliminar(int(id_estudiante))
    if eliminado:
        print("Estudiante eliminado correctamente.\n")
    else:
        print("No se encontró un estudiante con ese ID.\n")

#linea 32: pide que se ingrese el id de estudiante, esto se va a guardar en id_estudiante
#linea 34: si no hay id de estudiante va a imprimir id invalida
#Linea 38: eliminado es igual a la accion e eliminar ubicada en EstudianteControlador y ahora
#si estudiante es eliminado va a imprimir un mensaje diciendo que si se pudo eliminar
#si no va a imprimir que no se encontro el estudiante con ese id


def actualizar_estudiante():
    id_estudiante = input("Ingrese el ID del estudiante a actualizar: ")

    if not id_estudiante.isdigit():
        print("ID inválido.\n")
        return

    nombre = input("Nuevo nombre (dejar vacío para no cambiar): ")
    apellido = input("Nuevo apellido (dejar vacío para no cambiar): ")
    fecha_de_nacimiento = input("Nueva fecha de nacimiento (dejar vacío para no cambiar): ")
    dni = input("Nuevo DNI (dejar vacío para no cambiar): ")

    actualizado = EstudianteControlador.actualizar(
        int(id_estudiante),
        nombre if nombre else None,
        apellido if apellido else None,
        fecha_de_nacimiento if fecha_de_nacimiento else None,
        int(dni) if dni.isdigit() else None
    )

    if actualizado:
        print("Estudiante actualizado correctamente.\n")
    else:
        print("No se encontró un estudiante con ese ID o no se pudo actualizar.\n")

#linea 52: aca se pide que se ingrese el id del studiante, esto va a ser guardado en id_estudiante
#linea 54: si no hay id_estudiante va a imprimir id invalido
#(esto corrobora de que el id se encuentre en la base de datos no solo si el campo fue rellenado o no)


def main():
    while True:
        print("=== Sistema Estudiantil ===")
        print("1. Listar Estudiantes")
        print("2. Agregar Estudiante")
        print("3. Borrar Estudiante")
        print("4. Actualizar Estudiante")
        print("5. Salir")
        opcion = input("Opcion: ")

        if opcion == "1":
            mostrar_estudiantes()
        elif opcion == "2":
            agregar_estudiante()
        elif opcion == "3":
            borrar_estudiante()
        elif opcion == "4":
            actualizar_estudiante()
        elif opcion == "5":
            print("¡Chau!")
            break
        else:
            print("Opcion no valida.\n")

#linea 82: mientras sea verdad va a imprimir de la linea 83 a la 88 el menu
#linea 89: aca se pide que ingrese una opcion, esta se va aguardar en opcion
#linea de la 91 a 1010: estas son las opciones las cuales son seleccionables
#linea 102 y 103: del caso de que ninguna de las opciones concida con las otorgadas, va a imprimir opcion invalida

if __name__ == "__main__":
    EstudianteServicio.create_tabla()
    main()

#linea 105 a 107: esto se encarga de crear la tabla