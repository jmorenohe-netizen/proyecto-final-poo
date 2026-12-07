from app.models.persistencia import PersistenteJSON
from app.models.excepciones import DatosInvalidosError

class Cliente(PersistenteJSON):
    """Define el perfil del cliente"""
    def __init__(self, id_cliente, nombre, documento, email):
        if not id_cliente or not nombre:
            raise DatosInvalidosError("El ID y el nombre son obligatorios")
        self._id = id_cliente
        self._nombre = nombre
        self._documento = documento
        self.email = email

    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not valor.strip():
            raise DatosInvalidosError("El nombre no puede estar vacío")
        self._nombre = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if "@" not in valor:
            raise DatosInvalidosError("El email debe tener un @")
        self._email = valor.strip()

    def __str__(self):
        return f"Cliente: [{self._id}] - ({self._nombre}) ({self._documento})"

    def  __eq__(self, other):
        """Transforma 2 id idénticos en uno solo"""
        if not isinstance(other, Cliente):
            return False
        return self._id == other._id

    @classmethod
    def nombre_coleccion(cls):
        return "cliente"

    def obtener_id(self):
        return self._id

    def to_dict(self):
        return {"id": self._id, "nombre": self._nombre, "documento": self._documento, "email": self._email}

    @classmethod
    def from_dict(cls, data):
        return cls(id_cliente=data["id"], nombre=data["nombre"], documento=data["documento"], email=data["email"])

    