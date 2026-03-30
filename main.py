from cliente import Cliente
from tipos_cliente import ClientePremium, ClienteRegular
from database import crear_tabla, insertar_cliente
from json_manager import cargar_clientes, guardar_clientes
from api import validar_cliente_api, enviar_email_bienvenida
from gui import iniciar_gui

def main():
    crear_tabla()

    clientes = cargar_clientes()
    emails_existentes = {c.get("email") for c in clientes if isinstance(c, dict)}

    try:
        c1 = ClientePremium("Alex", "alex@gmail.com", "12345678", "Calle Falsa 123")
        c2 = ClienteRegular("Juan", "juan@gmail.com", "87654321", "Avenida Siempre Viva 456")

        for c in [c1, c2]:
            if c.get_email() in emails_existentes:
                print(f"Cliente con email {c.get_email()} ya existe, se omite.")
                continue

            if validar_cliente_api(c.get_email()):
                enviar_email_bienvenida(c.get_email())

            if insertar_cliente(c.nombre, c.get_email(), c._telefono):
                clientes.append({
                    "nombre": c.nombre,
                    "email": c.get_email(),
                    "telefono": c._telefono
                })
                emails_existentes.add(c.get_email())
            else:
                print(f"No se pudo insertar cliente {c.get_email()}, posiblemente ya existe.")

        guardar_clientes(clientes)

    except Exception as e:
        print("Error general:", e)

    # Iniciar interfaz
    iniciar_gui()

if __name__ == "__main__":
    main()