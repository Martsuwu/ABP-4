from cliente import Cliente

class ClienteRegular(Cliente):
    def __init__(self, nombre, email, telefono, direccion):
        super().__init__(nombre, email, telefono, direccion)
        self._tipo = "Regular"

    def tipo(self):
        return "Regular"

class ClientePremium(Cliente):
    def __init__(self, nombre, email, telefono, direccion):
        super().__init__(nombre, email, telefono, direccion)
        self._tipo = "Premium"

    def tipo(self):
        return "Premium"

class ClienteCorporativo(Cliente):
    def __init__(self, nombre, email, telefono, direccion):
        super().__init__(nombre, email, telefono, direccion)
        self._tipo = "Corporativo"

    def tipo(self):
        return "Corporativo"