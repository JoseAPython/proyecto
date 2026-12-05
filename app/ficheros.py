import json


class GestorFicheros:
    """Clase que gestiona la lectura y escritura de ficheros JSON"""

    def __init__(self, ruta: str):
        self._ruta = ruta

    def leer(self) -> dict:
        """Lee un fichero JSON y devuelve su contenido como un diccionario"""
        with open(self._ruta, 'r', encoding='utf-8') as f:
            return json.load(f)


    def añadir(self, datos: dict) -> None:
        """Añade un diccionario al fichero JSON"""
        diccionario_existente = self.leer()

        for clave in datos:
            if clave in diccionario_existente:
                raise ValueError(f"El dni '{clave}' ya existe")

        diccionario_existente.update(datos)

        with open(self._ruta, 'w', encoding='utf-8') as f:
            json.dump(diccionario_existente, f, indent=4, ensure_ascii=False)


    def eliminar(self, clave: str) -> None:
        """Elimina un elemento del fichero JSON por su DNI"""
        diccionario_existente = self.leer()

        if clave not in diccionario_existente:
            raise ValueError(f"El dni '{clave}' no existe")

        del diccionario_existente[clave]

        with open(self._ruta, 'w', encoding='utf-8') as f:
            json.dump(diccionario_existente, f, indent=4, ensure_ascii=False)


    def modificar(self, clave: str, datos: dict) -> None:
        """Modifica un elemento del fichero JSON por su DNI"""
        diccionario_existente = self.leer()

        if clave not in diccionario_existente:
            raise ValueError(f"El dni '{clave}' no existe")

        diccionario_existente[clave].update(datos)

        with open(self._ruta, 'w', encoding='utf-8') as f:
            json.dump(diccionario_existente, f, indent=4, ensure_ascii=False)


    def buscar(self, clave: str) -> dict:
        """Busca un elemento del fichero JSON por su DNI"""
        diccionario_existente = self.leer()

        if clave not in diccionario_existente:
            raise ValueError(f"El dni '{clave}' no existe")

        return diccionario_existente[clave]