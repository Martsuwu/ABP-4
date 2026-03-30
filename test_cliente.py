from cliente import Cliente
from validaciones import validar_email, validar_telefono
from database import crear_tabla, insertar_cliente
import os, sqlite3


def test_cliente():
    c = Cliente("Test", "test@gmail.com", "12345678", "Dirección Test")
    assert c.get_email() == "test@gmail.com"


def test_validaciones():
    assert validar_email("usuario@dominio.com")
    assert not validar_email("usuario@dominio")
    assert validar_telefono("12345678")
    assert not validar_telefono("1234abcd")


def test_database_uniqueness():
    db_path = "clientes.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    crear_tabla()
    assert insertar_cliente("Nombre", "dup@example.com", "12345678", "Dirección")
    assert not insertar_cliente("Nombre2", "dup@example.com", "87654321", "Dirección2")


def test_excepciones_personalizadas():
    from errors import EmailInvalidoError, TelefonoInvalidoError
    try:
        Cliente("Test", "malo@", "12345678", "Dirección Test")
        assert False
    except EmailInvalidoError:
        assert True

    try:
        Cliente("Test", "test@example.com", "123", "Dirección Test")
        assert False
    except TelefonoInvalidoError:
        assert True


if __name__ == "__main__":
    test_cliente()
    test_validaciones()
    test_database_uniqueness()
    print("Tests pasados correctamente")