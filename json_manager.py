import json
import os

RUTA = "data/clientes.json"


def guardar_clientes(lista_clientes):
    os.makedirs("data", exist_ok=True)
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(lista_clientes, f, indent=4, ensure_ascii=False)


def cargar_clientes():
    if not os.path.exists(RUTA):
        return []
    try:
        with open(RUTA, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []
    except Exception:
        return []


def actualizar_cliente_json(email, nuevos_datos):
    clientes = cargar_clientes()
    for c in clientes:
        if c.get("email") == email:
            c.update(nuevos_datos)
            break
    guardar_clientes(clientes)


def eliminar_cliente_json(email):
    clientes = cargar_clientes()
    clientes = [c for c in clientes if c.get("email") != email]
    guardar_clientes(clientes)