class ErrorDominio(Exception):
    """Clase inicial para las excepciones del sistema de reserva"""
    pass

class HabitacioneInsuficienteError(ErrorDominio):
    """Se muestra si la habitacion que pide el usuario no se encuentra disponible o si no hay habitaciones"""
    def __init__(self, mensaje="No hay disponibilidad de habitaciones en este momento"):
        super().__init__(mensaje)

class DatosInvalidosError(ErrorDominio):
    """El usuario ingresa valores negativos o fuera de un rango establecido"""
    def __init__(self, mensaje="Los datos digitados son inválidos"):
        super().__init__(mensaje)

class SobreRegistroError(ErrorDominio):
    """El usuario va a registrarse en una habitación ya ocupada"""
    def __init__(self, mensaje="La habitación ya fue registrada"):
        super().__init__(mensaje)