import json
import os
from abc import ABC, abstractmethod

class PersistenteJSON(ABC):
    """Clase para cargar y guardar objetos en JSON, siguiendo como base las plantillas user.py y product.py"""
    CARPETA_BASE = os.path.join('src', 'app', 'data')