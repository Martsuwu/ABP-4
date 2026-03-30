# ABP-4 

La Programación Orientada a Objetos (POO) es un paradigma de desarrollo que permite estructurar programas mediante el uso de clases y objetos. Este enfoque modela entidades del mundo real dentro del software, facilitando la organización, reutilización y mantenimiento del código.

La POO es fundamental en sistemas escalables porque permite reutilizar código mediante herencia, reduce errores mediante encapsulación y control de acceso a datos y permite implementar múltiples comportamientos usando polimorfismo.



# 1. Resumen del proyecto
Gestor de clientes en Python con:
- Arquitectura orientada a objetos.
- Persistencia en SQLite y JSON.
- Interfaz gráfica con Tkinter.
- Validación de datos (email y teléfono).
- Manejo de errores y logging.

# 2. Archivos principales
- `main.py` - Flujo de arranque y carga inicial.
- `cliente.py` - Clase base Cliente con validaciones.
- `tipos_cliente.py` - Subclases de cliente.
- `database.py` - SQLite: creación de tabla.
- `json_manager.py` - Guardar/cargar JSON.
- `api.py` - Validación de email por API.
- `gui.py` - Interfaz Tkinter.
- `validaciones.py` - Reglas de validación.
- `errors.py` - Excepciones personalizadas.
- `test_cliente.py` - Pruebas unitarias.

# 3. Roles o Tipos de Cliente
El sistema permite diferenciar entre tres tipos de clientes (roles):
- **Cliente Regular**
- **Cliente Premium**
- **Cliente Corporativo**

Cada tipo de cliente puede ser seleccionado al momento de crear un nuevo cliente y se almacena como atributo del objeto.
