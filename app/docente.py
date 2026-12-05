from .ficheros import GestorFicheros


class Docente:
    """Clase que representa y gestiona el diccionario de docentes"""

    def __init__(self):
        self._fichero = GestorFicheros("datos/docentes.json")

    def listar(self) -> dict:
        """Devuelve el diccionario de docentes"""
        return self._fichero.leer()

    def añadir(self, dni: str, datos: dict) -> None:
        """Añade un docente al diccionario"""
        self._fichero.añadir({dni: datos})

    def eliminar(self, dni: str) -> None:
        """Elimina un docente del diccionario"""
        self._fichero.eliminar(dni)

    def modificar(self, dni: str, datos: dict) -> None:
        """Modifica un docente del diccionario"""
        self._fichero.modificar(dni, datos) 

    def buscar(self, dni: str) -> dict:
        """Busca un docente en el diccionario"""
        return self._fichero.buscar(dni)

