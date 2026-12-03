from abc import ABC, abstractmethod

class EstrategiaCalculo(ABC):
    """Interfaz del patrón strategy para calcular el costo total"""
    @abstractmethod
    def calcular_total(self, subtotal):
        pass

    @abstractmethod
    def obtener_nombre(self):
        pass

class PrecioNormal(EstrategiaCalculo):
    "Es el precio normal sin descuentos"
    def calcular_total(self, subtotal):
        return subtotal

    def obtener_nombre(self):
        return "Tarifa Estándar"

class PrecioInfantil(EstrategiaCalculo):
    "Se aplica un 15% de descuento a los menores de edad"
    def calcular_total(self, subtotal):
        return subtotal * 0.85

    def obtener_nombre(self):
        return "Tarifa Infantil"

class Mayordomo(EstrategiaCalculo):
    "Se suma un 50% al precio por tener servicios del mayordomo"
    def calcular_total(self, subtotal):
        return subtotal * 1.5

    def obtener_nombre(self):
        return "Tarifa con Mayordomo incluido"
