import getpass
from datetime import datetime


class Logs:
    """Clase que gestiona las funciones y errores del sistema"""

    @staticmethod
    def registrar(funcion: str) -> None:
        """Registra el uso de una función en el sistema"""

        usuario = getpass.getuser()
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        with open("instituto.log", "a", encoding="utf-8") as f:
            f.write(f"{fecha} | {usuario} | {funcion}\n")


    @staticmethod
    def registrar_error(funcion: str, error: str) -> None:
        """Registra un error en el sistema"""

        usuario = getpass.getuser()
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        with open("instituto.log", "a", encoding="utf-8") as f:
            f.write(f"{fecha} | {usuario} | {funcion} | ERROR: {error}\n")