
# ==================================================
# SOFTWARE FJ
# Archivo: reservas.py
# Descripcion: Gestion integral de reservas
# ==================================================

from excepciones import (
    ErrorReserva,
    ErrorCliente,
    ErrorServicio,
    ErrorOperacion
)

from clientes import Cliente
from servicios import Servicio
from logs import registrar_evento, registrar_error


class Reserva:
    """Representa una reserva realizada por un cliente."""

    def __init__(self, identificacion, cliente, servicio, duracion):

        if not identificacion:
            raise ErrorReserva("Reservation ID is required.")

        if not isinstance(cliente, Cliente):
            raise ErrorCliente("Invalid customer for reservation.")

        if not isinstance(servicio, Servicio):
            raise ErrorServicio("Invalid service for reservation.")

        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool):
            raise ErrorReserva("Invalid reservation duration.")

        if duracion <= 0:
            raise ErrorReserva("Reservation duration must be positive.")

        self.__identificacion = identificacion
        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = duracion
        self.__estado = "Pending"
        self.__costo = 0

        registrar_evento(
            f"Reservation created: {identificacion}"
        )

    @property
    def identificacion(self):
        return self.__identificacion

    @property
    def cliente(self):
        return self.__cliente

    @property
    def servicio(self):
        return self.__servicio

    @property
    def duracion(self):
        return self.__duracion

    @property
    def estado(self):
        return self.__estado

    @property
    def costo(self):
        return self.__costo

    def confirmar(self):

        if self.__estado != "Pending":
            raise ErrorOperacion(
                "Only pending reservations can be confirmed."
            )

        self.__servicio.validar_parametros(self.__duracion)

        self.__estado = "Confirmed"

        registrar_evento(
            f"Reservation confirmed: {self.__identificacion}"
        )

        return True

    def cancelar(self):

        if self.__estado not in ("Pending", "Confirmed"):
            raise ErrorOperacion(
                "Reservation cannot be cancelled."
            )

        self.__estado = "Cancelled"

        registrar_evento(
            f"Reservation cancelled: {self.__identificacion}"
        )

        return True

    def procesar(self, impuesto=0, descuento=0):

        if self.__estado != "Confirmed":
            raise ErrorOperacion(
                "Only confirmed reservations can be processed."
            )

        try:
            self.__costo = self.__servicio.calcular_costo(
                self.__duracion,
                impuesto,
                descuento
            )

            if self.__costo < 0:
                raise ErrorReserva("Invalid reservation cost.")

            self.__estado = "Processed"

            registrar_evento(
                f"Reservation processed: {self.__identificacion}"
            )

            return self.__costo

        except Exception as error:
            registrar_error(
                "Reservation processing failed",
                error
            )

            raise ErrorReserva(
                "Could not process reservation."
            ) from error

    def describir(self):

        return (
            f"Reservation: {self.__identificacion} | "
            f"Customer: {self.__cliente.nombre} | "
            f"Service: {self.__servicio.nombre} | "
            f"Duration: {self.__duracion} hours | "
            f"Status: {self.__estado} | "
            f"Cost: ${self.__costo}"
        )


class GestorReservas:
    """Administra todas las reservas del sistema."""

    def __init__(self):
        self.reservas = []

    def crear_reserva(self, reserva):

        if not isinstance(reserva, Reserva):
            raise ErrorReserva("Invalid reservation object.")

        if any(
            r.identificacion == reserva.identificacion
            for r in self.reservas
        ):
            raise ErrorReserva("Reservation already exists.")

        self.reservas.append(reserva)

        registrar_evento(
            f"Reservation added: {reserva.identificacion}"
        )

    def buscar_reserva(self, identificacion):

        for reserva in self.reservas:
            if reserva.identificacion == identificacion:
                return reserva

        raise ErrorReserva("Reservation not found.")

    def listar_reservas(self):

        return [
            reserva.describir()
            for reserva in self.reservas
        ]
