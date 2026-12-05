from .ficheros import GestorFicheros


class Estudiante:
    """Clase que representa y gestiona el diccionario de estudiantes"""

    def __init__(self):
        self._fichero = GestorFicheros("datos/estudiantes.json")

    def listar(self) -> dict:
        """Devuelve el diccionario de estudiantes"""
        return self._fichero.leer()

    def añadir(self, dni: str, datos: dict) -> None:
        """Añade un estudiante al diccionario"""
        self._fichero.añadir({dni: datos})

    def eliminar(self, dni: str) -> None:
        """Elimina un estudiante del diccionario"""
        self._fichero.eliminar(dni)

    def modificar(self, dni: str, datos: dict) -> None:
        """Modifica un estudiante del diccionario"""
        self._fichero.modificar(dni, datos)

    def buscar(self, dni: str) -> dict:
        """Busca un estudiante en el diccionario"""
        return self._fichero.buscar(dni)

    