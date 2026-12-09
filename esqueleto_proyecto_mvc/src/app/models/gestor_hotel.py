from app.models.cliente import Cliente
from app.models.habitacion import HabitacionBase, HabitacionFactory
from app.models.servicios import ConDesayunoBuffet, ConAccesoSpa
from app.models.reserva import Reserva
from app.models.estrategia import PrecioNormal, PrecioInfantil, Mayordomo
from app.models.excepciones import DatosInvalidosError

class GestorHotel:
    """Usa el patrón Facade para gestionar el código y trabajar con él de manera más sencilla"""
    @staticmethod
    def registrar_cliente(id_cliente, nombre, documento, email):
        cliente = Cliente(id_cliente, nombre, documento, email)
        cliente.save()
        return cliente

    @staticmethod
    def registrar_habitacion(tipo, numero, precio = None, capacidad = None):
        hab = HabitacionFactory.crear_habitacion(tipo, numero, precio, capacidad)
        hab.save()
        return hab

    @staticmethod
    def crear_reserva(id_reserva, id_cliente, numero_habitacion, fecha_entrada, fecha_salida, tipo_tarifa = "normal", incluir_desayuno = False, incluir_spa = False):
        cliente = Cliente.load(id_cliente)
        habitacion = HabitacionBase.load(numero_habitacion)

        """Aquí se aplica el patrón decorator"""
        if incluir_desayuno:
            habitacion = ConDesayunoBuffet(habitacion)
        if incluir_spa:
            habitacion = ConAccesoSpa(habitacion)

        """Se aplica el patrón strategy"""
        estrategias = {"normal": PrecioNormal(), "infantil": PrecioInfantil(), "mayordomo": Mayordomo()}
        estrategia = estrategias.get(tipo_tarifa.lower())
        if not estrategia:
            raise DatosInvalidosError (f"Tarifa no valida: {tipo_tarifa}")

        reserva = Reserva(id_reserva, cliente, estrategia, fecha_entrada, fecha_salida)
        dias = reserva.calcular_dias_estadia()
        reserva.agregar_item(habitacion, dias)
        reserva.save()
        return reserva
