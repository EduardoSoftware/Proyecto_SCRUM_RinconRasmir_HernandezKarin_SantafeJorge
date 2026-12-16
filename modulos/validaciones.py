def cedula_existe(datos, cedula):
    cedula = cedula.strip()
    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            return True
    return False