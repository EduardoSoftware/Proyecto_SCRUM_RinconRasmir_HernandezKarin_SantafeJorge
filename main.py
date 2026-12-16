from modulos.persistencia import cargar_datos
from modulos.gestion import registrar_cliente, registrar_moto, crear_orden, consultar_por_placa

def mostrar_menu():
    print("\n==========================================")
    print("   TALLER MOTORÁPIDO - GESTIÓN DE TALLER  ")
    print("==========================================")
    print("1. Registrar cliente")
    print("2. Registrar motocicleta")
    print("3. Crear orden de servicio")
    print("4. Consultar estado por placa")
    print("5. Salir")
    print("==========================================")

def main():
    datos = cargar_datos()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            registrar_cliente(datos)
        elif opcion == "2":
            registrar_moto(datos)
        elif opcion == "3":
            crear_orden(datos)
        elif opcion == "4":
            consultar_por_placa(datos)
        elif opcion == "5":
            print("Cerrando el sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida, Por favor digite un número del 1 al 5.")

if __name__ == "__main__":
    main()