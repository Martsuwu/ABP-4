import re

def validar_email(email):
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(patron, email) is not None

def validar_telefono(telefono):
    return telefono.isdigit() and len(telefono) >= 8

def validar_direccion(direccion):
    return isinstance(direccion, str) and len(direccion.strip()) > 0