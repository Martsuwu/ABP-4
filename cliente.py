from validaciones import validar_email, validar_telefono, validar_direccion
from errors import EmailInvalidoError, TelefonoInvalidoError, DireccionInvalidaError

class Cliente:
    def __init__(self, nombre, email, telefono, direccion, tipo='Desconocido'):
        self.nombre = nombre
        self.set_email(email)
        self.set_telefono(telefono)
        self.set_direccion(direccion)
        self._tipo = tipo

    def set_email(self, email):
        if validar_email(email):
            self._email = email
        else:
            raise EmailInvalidoError("Email inválido")

    def get_email(self):
        return self._email

    def set_telefono(self, telefono):
        if validar_telefono(telefono):
            self._telefono = telefono
        else:
            raise TelefonoInvalidoError("Teléfono inválido")

    def get_telefono(self):
        return self._telefono

    def set_direccion(self, direccion):
        if validar_direccion(direccion):
            self._direccion = direccion
        else:
            raise DireccionInvalidaError("Dirección inválida")

    def get_direccion(self):
        return self._direccion

    def get_tipo(self):
        return getattr(self, '_tipo', 'Desconocido')

    def __str__(self):
        return f"{self.nombre} - {self._email} - {self._telefono} - {self._direccion} - {self._tipo}"

    def __eq__(self, other):
        return self._email == other._email