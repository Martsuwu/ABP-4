import logging
import tkinter as tk
from tkinter import messagebox, simpledialog
from cliente import Cliente
from database import insertar_cliente, obtener_clientes, actualizar_cliente, eliminar_cliente
from json_manager import cargar_clientes, guardar_clientes, actualizar_cliente_json, eliminar_cliente_json
from errors import EmailInvalidoError, TelefonoInvalidoError, DireccionInvalidaError
from tipos_cliente import ClienteRegular, ClientePremium, ClienteCorporativo
from api import validar_cliente_api, enviar_email_bienvenida

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.FileHandler('app.log', encoding='utf-8'), logging.StreamHandler()]
)

def iniciar_gui():
    ventana = tk.Tk()
    ventana.title("Gestor de Clientes")

    tk.Label(ventana, text="Nombre").pack()
    entry_nombre = tk.Entry(ventana)
    entry_nombre.pack()

    tk.Label(ventana, text="Email").pack()
    entry_email = tk.Entry(ventana)
    entry_email.pack()

    tk.Label(ventana, text="Teléfono").pack()
    entry_telefono = tk.Entry(ventana)
    entry_telefono.pack()

    tk.Label(ventana, text="Dirección").pack()
    entry_direccion = tk.Entry(ventana)
    entry_direccion.pack()

    tk.Label(ventana, text="Tipo de Cliente").pack()
    tipo_var = tk.StringVar(value="Regular")
    tipos = ["Regular", "Premium", "Corporativo"]
    tipo_menu = tk.OptionMenu(ventana, tipo_var, *tipos)
    tipo_menu.pack()

    def crear_cliente():
        print("Botón Crear Cliente presionado")
        try:
            tipo = tipo_var.get()
            email = entry_email.get()
            if not validar_cliente_api(email):
                messagebox.showerror("Error de validación", "Email inválido o no verificado.")
                return
            if tipo == "Regular":
                cliente = ClienteRegular(
                    entry_nombre.get(),
                    email,
                    entry_telefono.get(),
                    entry_direccion.get()
                )
            elif tipo == "Premium":
                cliente = ClientePremium(
                    entry_nombre.get(),
                    email,
                    entry_telefono.get(),
                    entry_direccion.get()
                )
            elif tipo == "Corporativo":
                cliente = ClienteCorporativo(
                    entry_nombre.get(),
                    email,
                    entry_telefono.get(),
                    entry_direccion.get()
                )
            else:
                cliente = Cliente(
                    entry_nombre.get(),
                    email,
                    entry_telefono.get(),
                    entry_direccion.get()
                )
            if not insertar_cliente(cliente.nombre, cliente.get_email(), cliente.get_telefono(), cliente.get_direccion(), tipo):
                messagebox.showerror("Error", "El cliente ya existe o no se pudo guardar en la base de datos.")
                return
            clientes = cargar_clientes()
            if any(c.get("email") == cliente.get_email() for c in clientes if isinstance(c, dict)):
                messagebox.showwarning("Advertencia", "El cliente ya estaba en JSON, solo se actualizó en DB.")
            else:
                clientes.append({"nombre": cliente.nombre, "email": cliente.get_email(), "telefono": cliente.get_telefono(), "direccion": cliente.get_direccion(), "tipo": tipo})
                guardar_clientes(clientes)
            enviar_email_bienvenida(cliente.get_email())
            logging.info(f"Cliente creado: {cliente.nombre} ({cliente.get_email()}) tipo {tipo}")
            messagebox.showinfo("Éxito", "Cliente creado correctamente.")
            entry_nombre.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            entry_telefono.delete(0, tk.END)
            entry_direccion.delete(0, tk.END)

        except (EmailInvalidoError, TelefonoInvalidoError) as e:
            logging.warning(f"Validación inválida en GUI: {e}")
            messagebox.showerror("Error de validación", str(e))
        except Exception as e:
            logging.error(f"Error inesperado en GUI: {e}")
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    tk.Button(ventana, text="Crear Cliente", command=crear_cliente).pack()

    def listar_clientes():
        print("Botón Listar Clientes presionado")
        clientes = obtener_clientes()
        if not clientes:
            messagebox.showinfo("Lista de Clientes", "No hay clientes registrados.")
            return
        lista = "\n".join([
            f"ID: {c[0]}, Nombre: {c[1]}, Email: {c[2]}, Tel: {c[3]}, Dir: {c[4]}, Tipo: {c[5]}"
            for c in clientes
        ])
        messagebox.showinfo("Lista de Clientes", lista)

    def editar_cliente():
        print("Botón Editar Cliente presionado")
        id_cliente = simpledialog.askinteger("Editar Cliente", "Ingrese ID del cliente:")
        if not id_cliente:
            return
        clientes_db = obtener_clientes()
        cliente = next((c for c in clientes_db if c[0] == id_cliente), None)
        if not cliente:
            messagebox.showerror("Error", "Cliente no encontrado.")
            return
        nuevo_nombre = simpledialog.askstring("Editar", "Nuevo nombre:", initialvalue=cliente[1])
        nuevo_email = simpledialog.askstring("Editar", "Nuevo email:", initialvalue=cliente[2])
        nuevo_telefono = simpledialog.askstring("Editar", "Nuevo teléfono:", initialvalue=cliente[3])
        nueva_direccion = simpledialog.askstring("Editar", "Nueva dirección:", initialvalue=cliente[4])
        try:
            if actualizar_cliente(id_cliente, nuevo_nombre, nuevo_email, nuevo_telefono, nueva_direccion):
                actualizar_cliente_json(cliente[2], {"nombre": nuevo_nombre, "email": nuevo_email, "telefono": nuevo_telefono, "direccion": nueva_direccion})
                messagebox.showinfo("Éxito", "Cliente actualizado.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar_cliente_gui():
        print("Botón Eliminar Cliente presionado")
        id_cliente = simpledialog.askinteger("Eliminar Cliente", "Ingrese ID del cliente:")
        if not id_cliente:
            return
        clientes_db = obtener_clientes()
        cliente = next((c for c in clientes_db if c[0] == id_cliente), None)
        if not cliente:
            messagebox.showerror("Error", "Cliente no encontrado.")
            return
        if messagebox.askyesno("Confirmar", f"¿Eliminar cliente {cliente[1]}?"):
            if eliminar_cliente(id_cliente):
                eliminar_cliente_json(cliente[2])
                messagebox.showinfo("Éxito", "Cliente eliminado.")

    tk.Button(ventana, text="Listar Clientes", command=listar_clientes).pack()
    tk.Button(ventana, text="Editar Cliente", command=editar_cliente).pack()
    tk.Button(ventana, text="Eliminar Cliente", command=eliminar_cliente_gui).pack()

    ventana.mainloop()