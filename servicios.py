
# ==================================================
# SOFTWARE FJ
# Archivo: servicios.py
# Descripcion: Gestion de servicios especializados
# ==================================================

from abc import abstractmethod

from entidades import Entidad
from excepciones import (
    ErrorServicio,
    ErrorValidacion,
    ErrorDisponibilidad,
    ErrorCalculo
)
from logs import registrar_evento, registrar_error


class Servicio(Entidad):
    """Clase abstracta que representa un servicio."""

    def __init__(self, identificacion, nombre, tarifa, disponible=True):

        super().__init__(identificacion, nombre)

        if not isinstance(tarifa, (int, float)) or isinstance(tarifa, bool):
            raise ErrorValidacion("Invalid service rate.")

        if tarifa <= 0:
            raise ErrorValidacion("Service rate must be greater than zero.")

        if not isinstance(disponible, bool):
            raise ErrorValidacion("Availability must be true or false.")

        self._tarifa = tarifa
        self._disponible = disponible

    @property
    def tarifa(self):
        return self._tarifa

    @property
    def disponible(self):
        return self._disponible

    def cambiar_disponibilidad(self, estado):

        if not isinstance(estado, bool):
            raise ErrorValidacion("Invalid availability status.")

        self._disponible = estado

        registrar_evento(
            f"Service availability changed: {self.nombre}"
        )

    def validar_disponibilidad(self):

        if not self._disponible:
            raise ErrorDisponibilidad(
                f"Service {self.nombre} is not available."
            )

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        """
        Calcula el costo con parametros opcionales.
        Esta variante permite calcular con o sin impuestos
        y descuentos.
        """

        try:
            if not isinstance(duracion, (int, float)):
                raise ErrorCalculo("Invalid duration.")

            if duracion <= 0:
                raise ErrorCalculo("Duration must be positive.")

            if not isinstance(impuesto, (int, float)):
                raise ErrorCalculo("Invalid tax percentage.")

            if not isinstance(descuento, (int, float)):
                raise ErrorCalculo("Invalid discount percentage.")

            if not 0 <= impuesto <= 100:
                raise ErrorCalculo("Tax must be between 0 and 100.")

            if not 0 <= descuento <= 100:
                raise ErrorCalculo("Discount must be between 0 and 100.")

            subtotal = self._tarifa * duracion
            valor_descuento = subtotal * descuento / 100
            subtotal -= valor_descuento

            total = subtotal + (subtotal * impuesto / 100)

            return round(total, 2)

        except ErrorCalculo as error:
            registrar_error("Service cost calculation failed", error)
            raise

    @abstractmethod
    def validar_parametros(self, duracion):
        pass

    @abstractmethod
    def describir(self):
        pass


class ReservaSala(Servicio):
    """Servicio especializado de reserva de salas."""

    def validar_parametros(self, duracion):

        self.validar_disponibilidad()

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorValidacion("Invalid room reservation duration.")

        if duracion > 12:
            raise ErrorValidacion("Room reservation cannot exceed 12 hours.")

        return True

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        return super().calcular_costo(duracion, impuesto, descuento)

    def describir(self):
        return (
            f"Room reservation: {self.nombre} | "
            f"Hourly rate: ${self.tarifa}"
        )


class AlquilerEquipo(Servicio):
    """Servicio especializado de alquiler de equipos."""

    def validar_parametros(self, duracion):

        self.validar_disponibilidad()

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorValidacion("Invalid equipment rental duration.")

        if duracion > 24:
            raise ErrorValidacion("Equipment rental cannot exceed 24 hours.")

        return True

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        return super().calcular_costo(duracion, impuesto, descuento)

    def describir(self):
        return (
            f"Equipment rental: {self.nombre} | "
            f"Hourly rate: ${self.tarifa}"
        )


class Asesoria(Servicio):
    """Servicio especializado de asesorias profesionales."""

    def validar_parametros(self, duracion):

        self.validar_disponibilidad()

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorValidacion("Invalid consulting duration.")

        if duracion > 8:
            raise ErrorValidacion("Consulting cannot exceed 8 hours.")

        return True

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)
        return super().calcular_costo(duracion, impuesto, descuento)

    def describir(self):
        return (
            f"Professional consulting: {self.nombre} | "
            f"Hourly rate: ${self.tarifa}"
        )


class GestorServicios:
    """Administra los servicios mediante una lista."""

    def __init__(self):
        self.servicios = []

    def agregar_servicio(self, servicio):

        if not isinstance(servicio, Servicio):
            raise ErrorServicio("Invalid service object.")

        if any(
            s.identificacion == servicio.identificacion
            for s in self.servicios
        ):
            raise ErrorServicio("Service already registered.")

        self.servicios.append(servicio)

        registrar_evento(
            f"Service registered: {servicio.nombre}"
        )

    def buscar_servicio(self, identificacion):

        for servicio in self.servicios:
            if servicio.identificacion == identificacion:
                return servicio

        raise ErrorServicio("Service not found.")

    def listar_servicios(self):

        return [
            servicio.describir()
            for servicio in self.servicios
        ]
