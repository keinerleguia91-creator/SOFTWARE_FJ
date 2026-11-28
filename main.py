
# ==================================================
# SOFTWARE FJ
# Archivo: main.py
# Descripcion: Ejecucion principal del sistema
# ==================================================

from clientes import Cliente, GestorClientes
from servicios import (
    ReservaSala,
    AlquilerEquipo,
    Asesoria,
    GestorServicios
)
from reservas import Reserva, GestorReservas

from excepciones import ErrorSistema

from logs import (
    iniciar_registro,
    cerrar_registro,
    registrar_evento,
    registrar_error
)


# Funcion para ejecutar pruebas sin detener el sistema
def ejecutar_prueba(descripcion, operacion):

    print("\n" + "=" * 65)
    print(descripcion)
    print("=" * 65)

    try:
        operacion()

    except ErrorSistema as error:
        print(f"Controlled error: {error}")
        registrar_error(descripcion, error)

    except Exception as error:
        print(f"Unexpected error: {error}")
        registrar_error("Unexpected system error", error)

    else:
        print("Operation completed successfully.")

    finally:
        print("Operation finished.")


def main():

    iniciar_registro()

    print("\n")
    print("*" * 65)
    print("       SOFTWARE FJ - INTEGRATED MANAGEMENT SYSTEM")
    print("*" * 65)

    gestor_clientes = GestorClientes()
    gestor_servicios = GestorServicios()
    gestor_reservas = GestorReservas()

    # ==================================================
    # 1. REGISTRO DE CLIENTES
    # ==================================================

    def registrar_cliente_1():
        cliente = Cliente(
            "C001",
            "John Smith",
            "john@gmail.com",
            "3001234567"
        )
        gestor_clientes.registrar_cliente(cliente)
        print(cliente.describir())

    ejecutar_prueba("TEST 1 - Register a valid customer",
                    registrar_cliente_1)

    # ==================================================
    # 2. REGISTRO DE CLIENTE INVALIDO
    # ==================================================

    def registrar_cliente_invalido():
        cliente = Cliente(
            "C002",
            "Mary Johnson",
            "invalid-email",
            "3001234567"
        )
        gestor_clientes.registrar_cliente(cliente)

    ejecutar_prueba("TEST 2 - Register an invalid customer",
                    registrar_cliente_invalido)

    # ==================================================
    # 3. REGISTRO DE OTRO CLIENTE
    # ==================================================

    def registrar_cliente_2():
        cliente = Cliente(
            "C003",
            "Robert Brown",
            "robert@gmail.com",
            "3107654321"
        )
        gestor_clientes.registrar_cliente(cliente)
        print(cliente.describir())

    ejecutar_prueba("TEST 3 - Register another customer",
                    registrar_cliente_2)

    # ==================================================
    # 4. CREAR SERVICIO DE SALA
    # ==================================================

    def crear_sala():
        servicio = ReservaSala(
            "S001",
            "Conference Room",
            50000
        )
        gestor_servicios.agregar_servicio(servicio)
        print(servicio.describir())

    ejecutar_prueba("TEST 4 - Create a room reservation service",
                    crear_sala)

    # ==================================================
    # 5. CREAR SERVICIO DE EQUIPOS
    # ==================================================

    def crear_equipo():
        servicio = AlquilerEquipo(
            "S002",
            "Laptop Rental",
            30000
        )
        gestor_servicios.agregar_servicio(servicio)
        print(servicio.describir())

    ejecutar_prueba("TEST 5 - Create an equipment rental service",
                    crear_equipo)

    # ==================================================
    # 6. CREAR SERVICIO DE ASESORIA
    # ==================================================

    def crear_asesoria():
        servicio = Asesoria(
            "S003",
            "Programming Consulting",
            80000
        )
        gestor_servicios.agregar_servicio(servicio)
        print(servicio.describir())

    ejecutar_prueba("TEST 6 - Create a consulting service",
                    crear_asesoria)

    # ==================================================
    # 7. INTENTAR CREAR SERVICIO INVALIDO
    # ==================================================

    def crear_servicio_invalido():
        servicio = ReservaSala(
            "S004",
            "Invalid Room",
            -5000
        )
        gestor_servicios.agregar_servicio(servicio)

    ejecutar_prueba("TEST 7 - Create an invalid service",
                    crear_servicio_invalido)

    # ==================================================
    # 8. CREAR RESERVA CORRECTA
    # ==================================================

    def crear_reserva():
        cliente = gestor_clientes.buscar_cliente("C001")
        servicio = gestor_servicios.buscar_servicio("S001")

        reserva = Reserva(
            "R001",
            cliente,
            servicio,
            3
        )

        gestor_reservas.crear_reserva(reserva)

        print(reserva.describir())

    ejecutar_prueba("TEST 8 - Create a valid reservation",
                    crear_reserva)

    # ==================================================
    # 9. CONFIRMAR RESERVA
    # ==================================================

    def confirmar_reserva():
        reserva = gestor_reservas.buscar_reserva("R001")
        reserva.confirmar()
        print(reserva.describir())

    ejecutar_prueba("TEST 9 - Confirm reservation",
                    confirmar_reserva)

    # ==================================================
    # 10. PROCESAR RESERVA CON IMPUESTO Y DESCUENTO
    # ==================================================

    def procesar_reserva():
        reserva = gestor_reservas.buscar_reserva("R001")

        total = reserva.procesar(
            impuesto=19,
            descuento=10
        )

        print(f"Final reservation cost: ${total:,.2f}")

    ejecutar_prueba("TEST 10 - Process reservation",
                    procesar_reserva)

    # ==================================================
    # 11. INTENTAR PROCESAR UNA RESERVA SIN CONFIRMAR
    # ==================================================

    def reserva_incorrecta():
        cliente = gestor_clientes.buscar_cliente("C003")
        servicio = gestor_servicios.buscar_servicio("S002")

        reserva = Reserva(
            "R002",
            cliente,
            servicio,
            2
        )

        gestor_reservas.crear_reserva(reserva)

        # La reserva esta pendiente, no confirmada
        reserva.procesar()

    ejecutar_prueba("TEST 11 - Process an unconfirmed reservation",
                    reserva_incorrecta)

    # ==================================================
    # 12. CANCELAR RESERVA
    # ==================================================

    def cancelar_reserva():
        reserva = gestor_reservas.buscar_reserva("R002")
        reserva.cancelar()
        print(reserva.describir())

    ejecutar_prueba("TEST 12 - Cancel reservation",
                    cancelar_reserva)

    # ==================================================
    # 13. INTENTAR USAR UN SERVICIO NO DISPONIBLE
    # ==================================================

    def servicio_no_disponible():
        servicio = gestor_servicios.buscar_servicio("S003")

        servicio.cambiar_disponibilidad(False)

        servicio.validar_disponibilidad()

    ejecutar_prueba("TEST 13 - Check unavailable service",
                    servicio_no_disponible)

    # ==================================================
    # 14. CALCULO DE COSTO CON DIFERENTES PARAMETROS
    # ==================================================

    def calcular_costo():
        servicio = gestor_servicios.buscar_servicio("S002")

        total_sin_descuento = servicio.calcular_costo(2)

        total_con_descuento = servicio.calcular_costo(
            2,
            impuesto=19,
            descuento=15
        )

        print(f"Cost without tax or discount: ${total_sin_descuento:,.2f}")
        print(f"Cost with tax and discount: ${total_con_descuento:,.2f}")

    ejecutar_prueba("TEST 14 - Calculate service costs",
                    calcular_costo)

    # ==================================================
    # 15. MOSTRAR CLIENTES
    # ==================================================

    def mostrar_clientes():
        print("\nREGISTERED CUSTOMERS:")

        for cliente in gestor_clientes.listar_clientes():
            print(cliente)

    ejecutar_prueba("TEST 15 - List customers",
                    mostrar_clientes)

    # ==================================================
    # 16. MOSTRAR SERVICIOS
    # ==================================================

    def mostrar_servicios():
        print("\nREGISTERED SERVICES:")

        for servicio in gestor_servicios.listar_servicios():
            print(servicio)

    ejecutar_prueba("TEST 16 - List services",
                    mostrar_servicios)

    # ==================================================
    # 17. MOSTRAR RESERVAS
    # ==================================================

    def mostrar_reservas():
        print("\nREGISTERED RESERVATIONS:")

        for reserva in gestor_reservas.listar_reservas():
            print(reserva)

    ejecutar_prueba("TEST 17 - List reservations",
                    mostrar_reservas)

    print("\n")
    print("*" * 65)
    print("       SOFTWARE FJ - SYSTEM EXECUTION COMPLETED")
    print("*" * 65)

    cerrar_registro()


# Punto de entrada del programa
if __name__ == "__main__":
    try:
        main()

    except Exception as error:
        print(f"Fatal system error: {error}")
        registrar_error("Fatal system error", error)

    finally:
        print("\nSoftware FJ execution finished.")
