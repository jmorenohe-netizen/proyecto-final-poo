from app.models.persistencia import PersistenteJSON
from app.models.estrategia import EstrategiaCalculo, PrecioNormal, Mayordomo
from app.models.excepciones import DatosInvalidosError

class DatosReserva:
    """Es una composición, debido a que no existiría sin la clase Transacción"""
    def __init__ (self, numero_habitacion, precio_dia, cantidad_dias):
        if cantidad_dias <= 0:
            raise DatosInvalidosError("La cantidad de días debe ser mayor a cero")
        self._numero_habitacion = numero_habitacion
        self._precio_unitario = precio_dia
        self._cantidad_dias = cantidad_dias

    def calcular_subtotal(self):
        return self._precio_unitario * self._cantidad_dias

    def to_dict(self):
        return {"numero_habitacion": self._numero_habitacion, "precio_unitario": self._precio_unitario, "cantidad_dias": self._cantidad_dias}

class Reserva(PersistenteJSON):
    """Clase principal que muestra la agregación, la composición y el patrón strategy"""
    def __init__ (self, id_transaccion, cliente, estrategia):
        self._id = id_transaccion
        self._cliente = cliente
        self._datos = []
        self._estrategia = estrategia or PrecioNormal()

    def agregar_item(self, item_modelo, cantidad_dias):
        """Se crean los datos internamente"""
        dato = DatosTransaccion(item_modelo.numero, item_modelo.precio, cantidad_dias)
        self._datos.append(dato)

    def cambiar_estrategia(self, nueva_estrategia: EstrategiaCalculo):
        """El comportamiento del patrón de cambia en el momento de ejecución"""
        self._estrategia = nueva_estrategia

    def calcular_total_final(self):
        subtotal = sum(d.calcular_subtotal() for d in self._datos)
        return self._estrategia.calcular_total(subtotal)

    @classmethod
    def nombre_coleccion(cls):
        return "reserva"

    def obtener_id(self):
        return str(self._id)

    def to_dict(self):
        """Convierte el objeto en un diccionario para guardarlo en JSON"""
        return {"id": self._id, "cliente_id": self._cliente.id, "estrategia": self._estrategia.obtener_nombre(), "detalles": [d.to_dict() for d in self._datos], "total": self.calcular_total_final()}
