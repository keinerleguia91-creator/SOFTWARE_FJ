
# ==================================================
# SOFTWARE FJ
# Archivo: clientes.py
# Descripcion: Gestion de clientes
# ==================================================

import re

from entidades import Entidad
from excepciones import ErrorCliente, ErrorValidacion
from logs import registrar_evento, registrar_error


class Cliente(Entidad):
    """
    Representa un cliente de Software FJ.
    Hereda de la clase abstracta Entidad.
    """

    def __init__(self, identificacion, nombre, correo, telefono):

        try:
            super().__init__(identificacion, nombre)

            if not isinstance(correo, str):
                raise ErrorValidacion("Invalid email format.")

            if not re.match(
                r"^[\w.+-]+@[\w-]+\.[\w.-]+$",
                correo
            ):
                raise ErrorValidacion("Invalid email address.")

            if not isinstance(telefono, str):
                raise ErrorValidacion("Phone must be text.")

            if not re.fullmatch(r"\d{7,15}", telefono):
                raise ErrorValidacion("Phone must contain 7 to 15 digits.")

            self.__correo = correo
            self.__telefono = telefono

            registrar_evento(
                f"Client registered: {self.identificacion}"
            )

        except (ValueError, ErrorValidacion) as error:
            registrar_error("Client registration failed", error)
            raise ErrorCliente("Could not register client.") from error

    @property
    def correo(self):
        return self.__correo

    @property
    def telefono(self):
        return self.__telefono

    def describir(self):
        return (
            f"Client: {self.nombre} | "
            f"Email: {self.__correo} | "
            f"Phone: {self.__telefono}"
        )


class GestorClientes:
    """Administra los clientes mediante una lista interna."""

    def __init__(self):
        self.clientes = []

    def registrar_cliente(self, cliente):

        if not isinstance(cliente, Cliente):
            raise ErrorCliente("Invalid client object.")

        if any(
            c.identificacion == cliente.identificacion
            for c in self.clientes
        ):
            raise ErrorCliente("Client already registered.")

        self.clientes.append(cliente)

        registrar_evento(
            f"Client added to list: {cliente.identificacion}"
        )

    def buscar_cliente(self, identificacion):

        for cliente in self.clientes:
            if cliente.identificacion == identificacion:
                return cliente

        raise ErrorCliente("Client not found.")

    def listar_clientes(self):

        return [
            cliente.describir()
            for cliente in self.clientes
        ]
