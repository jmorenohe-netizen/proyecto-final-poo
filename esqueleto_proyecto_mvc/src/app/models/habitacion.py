from abc import ABC, abstractmethod
from app.models.persistencia import PersistenteJSON
from app.models.excepciones import DatosInvalidosError

class HabitacionBase(PersistenteJSON, ABC):
    """Características de la habitación base"""
    def __init__(self, numero, precio, capacidad):
        if not numero:
            raise DatosInvalidosError("El número de habitación es obligatorio")
        self._numero = str(numero)
        self.precio = precio
        self.capacidad = capacidad

    @property
    def numero(self):
        return self._numero

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        """Valida que el precio de la habitación sea mayor a cero"""
        if valor <= 0:
            raise DatosInvalidosError("El precio de la habitación debe ser mayor a cero")
        self._precio = float(valor)

    @property
    def capacidad(self):
        return self._capacidad

    @capacidad.setter
    def capacidad (self, valor):
        """Valida que la capacidad sea lógica"""
        if valor <= 0:
            raise DatosInvalidosError("La capacidad debe ser de al menos una persona")
        self._capacidad = int(valor)

    @abstractmethod
    def obtener_tipo(self):
        pass

    def __str__(self):
        """Muestra las características de la habitación"""
        return f"Hab. {self._numero} ({self.obtener_tipo()}) - ${self._precio}/noche"

    def __eq__(self, other):
        """Transforma 2 números idénticos en uno solo"""
        if not isinstance(other, HabitacionBase):
            return False
        return self._numero == other._numero

    def __add__(self, other):
        """Suma el precio de una habitación con el de otra o con otro número"""
        if isinstance(other, HabitacionBase):
            return self._precio + other._precio
        if isinstance(other, (int, float)):
            return self._precio + other
        raise TypeError("Solo se puede sumar otra habitación o valor numérico")

    @classmethod
    def nombre_coleccion(cls):
        return "habitacion"

    def obtener_id(self):
        return self._numero

    def to_dict(self) -> dict:
        return {"numero": self._numero, "tipo": self.obtener_tipo(), "precio": self._precio, "capacidad": self._capacidad}

    @classmethod
    def from_dict(cls, data):
        return HabitacionFactory.crear_habitacion(tipo=data["tipo"], numero=data["numero"], precio=data["precio"], capacidad=data["capacidad"])

class HabitacionEstandar(HabitacionBase):
    def obtener_tipo(self):
        return "Estandar"

class HabitacionSuite(HabitacionBase):
    def obtener_tipo(self):
        return "Suite"

class HabitacionFamiliar(HabitacionBase):
    def obtener_tipo(self):
        return "Familiar"

class HabitacionFactory:
    @staticmethod
    def crear_habitacion(tipo, numero, precio, capacidad):
        tipo_norm = tipo.strip().lower()
        if tipo_norm in ("estandar", "estándar"):
            return HabitacionEstandar(numero, precio or 150000.0, capacidad or 2)
        elif tipo_norm == "suite":
            return HabitacionSuite(numero, precio or 350000.0, capacidad or 2)
        elif tipo_norm == "familiar":
            return HabitacionFamiliar(numero, precio or 280000.0, capacidad or 4)
        raise DatosInvalidosError(f"Tipo de habitación desconocido: {tipo}")

    