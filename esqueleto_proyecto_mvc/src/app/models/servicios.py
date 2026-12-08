from abc import ABC
from app.models.habitacion import HabitacionBase

class ServicioHabitacionDecorator(HabitacionBase, ABC):
    """Se utiliza el patrón de diseño Decorator"""
    def __init__(self, habitacion: HabitacionBase):
        self._habitacion = habitacion

    @property
    def numero(self):
        return self._habitacion.numero

    @property
    def precio(self):
        return self._habitacion.precio

    @property
    def capacidad(self):
        return self._habitacion.capacidad

    def obtener_tipo(self):
        return self._habitacion.obtener_tipo()

class ConDesayunoBuffet(ServicioHabitacionDecorator):
    COSTO_EXTRA = 35000.0

    @property
    def precio(self):
        return self._habitacion._precio + self.COSTO_EXTRA

    def obtener_tipo(self):
        return f"{self._habitacion.obtener_tipo()} + Desayuno Buffet"

class ConAccesoSpa(ServicioHabitacionDecorator):
    COSTO_EXTRA = 60000.0

    @property
    def precio(self):
        return self._habitacion.precio + self.COSTO_EXTRA

    def obtener_tipo(self):
        return f"{self._habitacion.obtener_tipo()} + Acceso Spa"