
# ============================================
# SOFTWARE FJ
# Archivo: excepciones.py
# Descripcion: Excepciones personalizadas
# ============================================

class ErrorSistema(Exception):
    """Excepcion base del sistema Software FJ."""
    pass


class ErrorValidacion(ErrorSistema):
    """Se presenta cuando los datos no son validos."""
    pass


class ErrorCliente(ErrorSistema):
    """Se presenta cuando existe un problema con un cliente."""
    pass


class ErrorServicio(ErrorSistema):
    """Se presenta cuando existe un problema con un servicio."""
    pass


class ErrorReserva(ErrorSistema):
    """Se presenta cuando una reserva no es valida."""
    pass


class ErrorDisponibilidad(ErrorServicio):
    """Se presenta cuando un servicio no esta disponible."""
    pass


class ErrorOperacion(ErrorSistema):
    """Se presenta cuando se intenta realizar una operacion no permitida."""
    pass


class ErrorCalculo(ErrorSistema):
    """Se presenta cuando ocurre un error en un calculo."""
    pass
