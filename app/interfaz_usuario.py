from .gestion_instituto import GestorInstituto
from .registrar import Logs


def cargarInterfaz() -> None:
    """Ejecuta la interfaz de usuario"""
    gestor = GestorInstituto()

    mostrarBannerInicio()
    mostrarMenuPrincipal(gestor)
    mostrarBannerFin()


def mostrarBannerInicio() -> None:
    print("\n===================================")
    print("    GESTIÓN DE CENTRO EDUCATIVO")
    print("===================================")


def mostrarBannerFin() -> None:
    print("\n===================================")
    print("         CERRANDO PROGRAMA")
    print("===================================")


def mostrarMenuPrincipal(gestor: GestorInstituto) -> None:

    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Listar estudiantes")
        print("2. Listar profesores")
        print("3. Crear estudiante")
        print("4. Eliminar estudiante")
        print("5. Crear profesor")
        print("6. Eliminar profesor")
        print("7. Modificar estudiante")
        print("8. Modificar profesor")
        print("9. Buscar estudiante")
        print("10. Buscar profesor")
        print("11. Salir")

        opcion = input("\nSelecciona una opción: ")

        if opcion == "11":
            Logs.registrar("salir")
            break

        accion = ""

        try:
            
            match opcion:
                case "1":
                    accion = "listar_estudiantes"
                    mostrarRegistros(gestor.listar_estudiantes())

                case "2":
                    accion = "listar_docentes"
                    mostrarRegistros(gestor.listar_docentes())

                case "3":
                    accion = "añadir_estudiante"
                    dni = input("DNI: ")
                    datos = pedirDatosEstudiante()
                    gestor.añadir_estudiante(dni, datos)
                    print("Estudiante añadido correctamente.")

                case "4":
                    accion = "eliminar_estudiante"
                    dni = input("DNI del estudiante: ")
                    gestor.eliminar_estudiante(dni)
                    print("Estudiante eliminado correctamente.")

                case "5":
                    accion = "añadir_docente"
                    dni = input("DNI: ")
                    datos = pedirDatosDocente()
                    gestor.añadir_docente(dni, datos)
                    print("Profesor añadido correctamente.")

                case "6":
                    accion = "eliminar_docente"
                    dni = input("DNI del profesor: ")
                    gestor.eliminar_docente(dni)
                    print("Profesor eliminado correctamente.")

                case "7":
                    accion = "modificar_estudiante"
                    dni = input("DNI del estudiante: ")
                    gestor.buscar_estudiante(dni)
                    datos = pedirModificacionEstudiante(dni)

                    if not datos:
                        print("No se han indicado cambios.")
                        continue

                    gestor.modificar_estudiante(dni, datos)
                    print("Estudiante modificado correctamente.")

                case "8":
                    accion = "modificar_docente"
                    dni = input("DNI del profesor: ")
                    gestor.buscar_docente(dni)
                    datos = pedirModificacionDocente(dni)

                    if not datos:
                        print("No se han indicado cambios.")
                        continue

                    gestor.modificar_docente(dni, datos)
                    print("Profesor modificado correctamente.")

                case "9":
                    accion = "buscar_estudiante"
                    dni = input("DNI del estudiante: ")
                    datos = gestor.buscar_estudiante(dni)
                    mostrarRegistros({dni: datos})

                case "10":
                    accion = "buscar_docente"
                    dni = input("DNI del profesor: ")
                    datos = gestor.buscar_docente(dni)
                    mostrarRegistros({dni: datos})

                case _:
                    print("Opción no válida.")
                    continue

            Logs.registrar(accion)

        except Exception as error:  # noqa: BLE001
            print(f"\nSe ha producido un error: {error}")
            Logs.registrar_error(accion, str(error))


def mostrarRegistros(registros: dict) -> None:

    if not registros:
        print("No hay registros disponibles.")
        return

    for dni, datos in registros.items():
        print(f"\nDNI: {dni}")

        for campo, valor in datos.items():
            print(f"{campo.capitalize()}: {valor}")


def pedirDatosEstudiante() -> dict:
    """Solicita los datos de un estudiante"""

    datos = {}

    datos["nombre"] = input("Nombre: ")
    datos["apellidos"] = input("Apellidos: ")
    datos["ciclo"] = input("Ciclo: ")
    datos["curso"] = int(input("Curso: "))

    return datos


def pedirDatosDocente() -> dict:
    """Solicita los datos de un docente"""

    datos = {}

    datos["nombre"] = input("Nombre: ")
    datos["apellidos"] = input("Apellidos: ")
    datos["especialidad"] = input("Especialidad: ")
    datos["ciclos"] = input("Ciclos: ")
    datos["modulos"] = input("Módulos: ")

    return datos


def pedirModificacionEstudiante(dni: str) -> dict:
    """Solicita los nuevos datos de un estudiante"""

    print(f"\nModificando estudiante {dni}.")
    print("Deja en blanco los campos que no quieras modificar.")

    datos = {}

    nombre = input("Nuevo nombre: ")
    apellidos = input("Nuevos apellidos: ")
    ciclo = input("Nuevo ciclo: ")
    curso = input("Nuevo curso: ")

    if nombre:
        datos["nombre"] = nombre

    if apellidos:
        datos["apellidos"] = apellidos

    if ciclo:
        datos["ciclo"] = ciclo

    if curso:
        datos["curso"] = int(curso)

    return datos


def pedirModificacionDocente(dni: str) -> dict:
    """Solicita los nuevos datos de un docente"""

    print(f"\nModificando docente {dni}.")
    print("Deja en blanco los campos que no quieras modificar.")

    datos = {}

    nombre = input("Nuevo nombre: ")
    apellidos = input("Nuevos apellidos: ")
    especialidad = input("Nueva especialidad: ")
    ciclos = input("Nuevos ciclos: ")
    modulos = input("Nuevos módulos: ")

    if nombre:
        datos["nombre"] = nombre

    if apellidos:
        datos["apellidos"] = apellidos

    if especialidad:
        datos["especialidad"] = especialidad

    if ciclos:
        datos["ciclos"] = ciclos

    if modulos:
        datos["modulos"] = modulos

    return datos