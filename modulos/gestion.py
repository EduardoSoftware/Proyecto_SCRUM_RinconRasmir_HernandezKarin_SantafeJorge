from modulos.persistencia import guardar_datos
from modulos.validaciones import cedula_existe, validar_formato_placa, placa_existe

MECANICOS = ["Carlos", "Andrés", "Mateo"]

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

def crear_orden(datos):
    print("\n--- CREAR ORDEN DE SERVICIO ---")
    placa = input("Ingrese la placa de la moto: ").strip().upper()
    if not placa_existe(datos, placa):
        print("Error: La placa no está registrada en el sistema. Registre la moto primero.")
        return

    falla = input("Describa qué le pasa a la moto: ").strip()

    print("\nSeleccione el mecánico asignado:")
    for i, mecanico in enumerate(MECANICOS, start=1):
        print(f"{i}. {mecanico}")

    opcion = input("Opción (1-3): ").strip()
    if opcion not in ["1", "2", "3"]:
        print("Error: Opción de mecánico inválida. Orden cancelada.")
        return

    mecanico_asignado = MECANICOS[int(opcion) - 1]
    numero_orden = len(datos["ordenes"]) + 1

    nueva_orden = {
        "id_orden": numero_orden,
        "placa": placa,
        "falla": falla,
        "mecanico": mecanico_asignado,
        "estado": "Recibida"
    }

    datos["ordenes"].append(nueva_orden)
    guardar_datos(datos)
    print(f"Orden #{numero_orden} creada para la placa {placa}. Estado inicial: Recibida.")

def consultar_por_placa(datos):
    print("\n--- CONSULTAR ESTADO DE MOTO ---")
    placa = input("Ingrese la placa a buscar: ").strip().upper()

    moto_encontrada = None
    for moto in datos["motos"]:
        if moto["placa"] == placa:
            moto_encontrada = moto
            break

    if not moto_encontrada:
        print("No se encontró ninguna motocicleta con esa placa.")
        return

    # Buscar nombre del dueño
    nombre_dueno = "Desconocido"
    for cliente in datos["clientes"]:
        if cliente["cedula"] == moto_encontrada["cedula_cliente"]:
            nombre_dueno = cliente["nombre"]
            break

    print(f"\nMoto: {moto_encontrada['marca']} ({moto_encontrada['modelo']}) | Placa: {placa}")
    print(f"Propietario: {nombre_dueno}")

    # Buscar órdenes asociadas a esa placa
    ordenes_moto = [o for o in datos["ordenes"] if o["placa"] == placa]
    if not ordenes_moto:
        print("Estado: Sin órdenes de servicio registradas.")
    else:
        for orden in ordenes_moto:
            print(f" -> Orden #{orden['id_orden']} | Estado: {orden['estado']} | Mecánico: {orden['mecanico']} | Falla: {orden['falla']}")