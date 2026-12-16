def cedula_existe(datos, cedula):
    cedula = cedula.strip()
    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            return True
    return False

def validar_formato_placa(placa):
    # Limpiamos espacios y pasamos a mayúsculas
    placa = placa.strip().upper()
    
    # Debe tener exactamente 6 caracteres
    if len(placa) != 6:
        return False
        
    letras_inicio = placa[0:3]
    numeros_medio = placa[3:5]
    letra_final = placa[5]
    
    # Verificamos: 3 letras + 2 números + 1 letra
    if letras_inicio.isalpha() and numeros_medio.isdigit() and letra_final.isalpha():
        return True
    return False

def placa_existe(datos, placa):
    placa = placa.strip().upper()
    for moto in datos["motos"]:
        if moto["placa"] == placa:
            return True
    return False