class ClienteError(Exception):
    """Excepción base para errores de cliente."""
    pass


class EmailInvalidoError(ClienteError):
    """Email no cumple el formato requerido."""
    pass


class TelefonoInvalidoError(ClienteError):
    """Teléfono no cumple el formato requerido."""
    pass


class DireccionInvalidaError(ClienteError):
    """Dirección no es válida."""
    pass


class ClienteDuplicadoError(ClienteError):
    """Cliente con el mismo email ya existe."""
    pass
