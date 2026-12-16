from modulos.persistencia import guardar_datos
from modulos.validaciones import cedula_existe, validar_formato_placa, placa_existe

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

def registrar_moto(datos):
    print("\n--- REGISTRAR MOTOCICLETA ---")
    cedula = input("Ingrese la cédula del dueño de la moto: ").strip()
    if not cedula_existe(datos, cedula):
        print("Error: No existe un cliente con esa cédula. Regístrelo primero.")
        return

    placa = input("Ingrese la placa (Ej. ABC12D): ").strip().upper()
    if not validar_formato_placa(placa):
        print("Error: Formato de placa inválido. Debe ser 3 letras, 2 números y 1 letra (Ej. ABC12D).")
        return

    if placa_existe(datos, placa):
        print("Error: Ya existe una motocicleta registrada con esa placa.")
        return

    marca = input("Ingrese la marca de la moto: ").strip()
    modelo = input("Ingrese el modelo (año): ").strip()
    kilometraje = input("Ingrese el kilometraje de ingreso: ").strip()

    nueva_moto = {
        "placa": placa,
        "cedula_cliente": cedula,
        "marca": marca,
        "modelo": modelo,
        "kilometraje": kilometraje
    }

    datos["motos"].append(nueva_moto)
    guardar_datos(datos)
    print(f"Motocicleta de placa '{placa}' registrada correctamente.")
