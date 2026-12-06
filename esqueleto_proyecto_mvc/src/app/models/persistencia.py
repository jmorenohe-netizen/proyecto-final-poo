import json
import os
from abc import ABC, abstractmethod

class PersistenteJSON(ABC):
    """Clase para cargar y guardar objetos en JSON, siguiendo como base las plantillas user.py y product.py"""
    CARPETA_BASE = os.path.join('src', 'app', 'data')

    @classmethod
    @abstractmethod
    def nombre_coleccion(cls):
        """Aquí se define el nombre de la subcarpetas y los sufijos"""
        pass

    @abstractmethod
    def obtener_id(self):
        """Devuelve un identificador único del objeto"""
        pass

    @abstractmethod
    def to_dict(self):
        """Convierte el objeto a diccionario"""
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data):
        """Reconstruye el objeto desde un diccionario"""
        pass

    def save(self):
        """Guarda el objeto en un archivo JSON"""
        coleccion = self.nombre_coleccion()
        data_dir = os.path.join(self.CARPETA_BASE, coleccion)
        os.makedirs(data_dir, exist_ok=True)

        file_path = os.path.join(data_dir, f"{self.obtener_id()}_{coleccion}.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=4, ensure_ascii=False)

    @classmethod
    def load(cls, item_id):
        """Carga un objeto desde un archivo JSON"""
        coleccion = cls.nombre_coleccion()
        file_path = os.path.join(cls.CARPETA_BASE, coleccion, f"{item_id}_{coleccion}.json")
        if os.path.exists(file_path):
            with open (file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return cls.from_dict(data)
        return None

    @classmethod
    def get_all(cls):
        """Obtiene todos los productos guardados"""
        coleccion = cls.nombre_coleccion()
        data_dir = os.path.join(cls.CARPETA_BASE, coleccion)
        items = []
        sufijo = f"_{coleccion}.json"
        if os.path.exists(data_dir):
            for filename in os.listdir(data_dir):
                if filename.endswith(sufijo):
                    item_id = filename.replace(sufijo, '')
                    item = cls.load(item_id)
                    if item:
                        items.append(item)
        return items

    def delete(self):
        """Elimina el archivo del objeto"""
        coleccion = self.nombre_coleccion()
        file_path = os.path.join(self.CARPETA_BASE, coleccion, f"{self.obtener_id()}_{coleccion}.json")
        if os.path.exists(file_path):
            os.remove(file_path)