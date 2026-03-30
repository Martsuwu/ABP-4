import sqlite3
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.FileHandler('app.log', encoding='utf-8'), logging.StreamHandler()]
)


def conectar():
    return sqlite3.connect("clientes.db")


def crear_tabla():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                telefono TEXT NOT NULL,
                direccion TEXT NOT NULL,
                tipo TEXT NOT NULL DEFAULT 'Regular'
            )
        """)

def insertar_cliente(nombre, email, telefono, direccion, tipo="Regular"):
    try:
        with conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO clientes (nombre, email, telefono, direccion, tipo) VALUES (?, ?, ?, ?, ?)", (nombre, email, telefono, direccion, tipo))
            conn.commit()
        logging.info(f"Cliente insertado: {email} ({tipo})")
        return True
    except sqlite3.IntegrityError:
        logging.warning(f"Intento de insertar cliente duplicado: {email}")
        return False
    except Exception as e:
        logging.error(f"Error al insertar cliente {email}: {e}")
        raise e


def obtener_clientes():
    try:
        with conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nombre, email, telefono, direccion, tipo FROM clientes")
            return cursor.fetchall()
    except Exception as e:
        logging.error(f"Error al obtener clientes: {e}")
        return []


def actualizar_cliente(id_cliente, nombre, email, telefono, direccion, tipo="Regular"):
    try:
        with conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE clientes SET nombre=?, email=?, telefono=?, direccion=?, tipo=? WHERE id=?", (nombre, email, telefono, direccion, tipo, id_cliente))
            conn.commit()
        logging.info(f"Cliente actualizado: {email} ({tipo})")
        return True
    except Exception as e:
        logging.error(f"Error al actualizar cliente {email}: {e}")
        return False


def eliminar_cliente(id_cliente):
    try:
        with conectar() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clientes WHERE id=?", (id_cliente,))
            conn.commit()
        logging.info(f"Cliente eliminado: ID {id_cliente}")
        return True
    except Exception as e:
        logging.error(f"Error al eliminar cliente {id_cliente}: {e}")
        return False