from app.models.persistencia import PersistenteJSON
from app.models.estrategia import EstrategiaCalculo, PrecioNormal, Mayordomo, PrecioInfantil
from app.models.excepciones import DatosInvalidosError
from app.models.cliente import Cliente
from datetime import datetime

class DatosReserva:
    """Es una composición, debido a que no existiría sin la clase Transacción"""
    def __init__ (self, numero_habitacion, precio_dia, cantidad_dias):
        if cantidad_dias <= 0:
            raise DatosInvalidosError("La cantidad de días debe ser mayor a cero")
        self._numero_habitacion = numero_habitacion
        self._precio_dia = precio_dia
        self._cantidad_dias = cantidad_dias

    def calcular_subtotal(self):
        return self._precio_dia * self._cantidad_dias

    def to_dict(self):
        return {"numero_habitacion": self._numero_habitacion, "precio_unitario": self._precio_dia, "cantidad_dias": self._cantidad_dias}

class Reserva(PersistenteJSON):
    """Clase principal que muestra la agregación, la composición y el patrón strategy"""
    def __init__ (self, id_reserva, cliente, estrategia, fecha_entrada, fecha_salida):
        self._id = id_reserva
        self._cliente = cliente
        self._datos = []
        self._estrategia = estrategia or PrecioNormal()

        try:
            f_in = datetime.strptime(fecha_entrada, "%Y-%m-%d")
            f_out = datetime.strptime(fecha_salida, "%Y-%m-%d")
        except ValueError:
            raise DatosInvalidosError("Las fechas deben tener formato YYYY-MM-DD.")
            
        if f_out <= f_in:
            raise DatosInvalidosError("La fecha de salida debe ser posterior a la fecha de entrada.")

        self._fecha_entrada = fecha_entrada
        self._fecha_salida = fecha_salida

    @property
    def fecha_entrada(self):
        return self._fecha_entrada

    @property
    def fecha_salida(self):
        return self._fecha_salida

    def calcular_dias_estadia(self):
        f_in = datetime.strptime(self._fecha_entrada, "%Y-%m-%d")
        f_out = datetime.strptime(self._fecha_salida, "%Y-%m-%d")
        return (f_out - f_in).days

    def agregar_item(self, item_modelo, cantidad_dias):
        """Se crean los datos internamente"""
        dato = DatosReserva(item_modelo.numero, item_modelo.precio, cantidad_dias)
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
        return {"id": self._id, "cliente_id": self._cliente.id if self._cliente else None, "fecha_entrada": self._fecha_entrada,
            "fecha_salida": self._fecha_salida, "estrategia": self._estrategia.obtener_nombre(), "datos": [d.to_dict() for d in self._datos], "total": self.calcular_total_final()}

    @classmethod
    def from_dict(cls, data):
        mapa_estrategias = {"Tarifa Estándar": PrecioNormal(), "Tarifa Infantil": PrecioInfantil(), "Tarifa con Mayordomo incluido": Mayordomo()}
        estrategia = mapa_estrategias.get(data.get("estrategia"), PrecioNormal())
        cliente_id = data.get("cliente_id")
        cliente = Cliente.load(cliente_id) if cliente_id else None
        reserva = cls(data["id"], cliente, estrategia, data["fecha_entrada"], data["fecha_salida"])
        for d in data.get("datos", []):
            dato = DatosReserva(d["numero_habitacion"], d["precio_unitario"], d["cantidad_dias"])
            reserva._datos.append(dato)
        return reserva
