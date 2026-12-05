from .docente import Docente
from .estudiante import Estudiante


class GestorInstituto:
    """Clase que gestiona las operaciones relacionadas con docentes y estudiantes"""

    def __init__(self):
        self.docentes = Docente()
        self.estudiantes = Estudiante()

    def listar_docentes(self) -> dict:
        """Devuelve el diccionario de docentes"""
        return self.docentes.listar()

    def listar_estudiantes(self) -> dict:
        """Devuelve el diccionario de estudiantes"""
        return self.estudiantes.listar()

    def añadir_docente(self, dni: str, datos: dict) -> None:
        """Añade un docente al diccionario"""
        self.docentes.añadir(dni, datos)

    def añadir_estudiante(self, dni: str, datos: dict) -> None:
        """Añade un estudiante al diccionario"""
        self.estudiantes.añadir(dni, datos)

    def eliminar_docente(self, dni: str) -> None:
        """Elimina un docente del diccionario"""
        self.docentes.eliminar(dni)

    def eliminar_estudiante(self, dni: str) -> None:
        """Elimina un estudiante del diccionario"""
        self.estudiantes.eliminar(dni)

    def modificar_docente(self, dni: str, datos: dict) -> None:
        """Modifica un docente del diccionario"""
        self.docentes.modificar(dni, datos)

    def modificar_estudiante(self, dni: str, datos: dict) -> None:
        """Modifica un estudiante del diccionario"""
        self.estudiantes.modificar(dni, datos)

    def buscar_docente(self, dni: str) -> dict:
        """Busca un docente en el diccionario"""
        return self.docentes.buscar(dni)

    def buscar_estudiante(self, dni: str) -> dict:
        """Busca un estudiante en el diccionario"""
        return self.estudiantes.buscar(dni)