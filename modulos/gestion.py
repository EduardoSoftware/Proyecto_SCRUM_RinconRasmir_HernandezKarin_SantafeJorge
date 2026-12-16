from modulos.persistencia import guardar_datos
from modulos.validaciones import cedula_existe

def registrar_cliente(datos):
    print("\n--- REGISTRAR NUEVO CLIENTE ---")
    cedula = input("Ingrese la cédula del cliente: ").strip()
    if not cedula:
        print("Error: La cédula no puede estar vacía.")
        return

    if cedula_existe(datos, cedula):
        print("Aviso: Ya existe un cliente registrado con esa cédula.")
        return

    nombre = input("Ingrese el nombre completo: ").strip()
    celular = input("Ingrese el número de celular: ").strip()

    nuevo_cliente = {
        "cedula": cedula,
        "nombre": nombre,
        "celular": celular
    }

    datos["clientes"].append(nuevo_cliente)
    guardar_datos(datos)
    print(f"Cliente '{nombre}' registrado con éxito.")
