from modulos.persistencia import cargar_datos
from modulos.gestion import registrar_cliente

def mostrar_menu():
    print("\n==========================================")
    print("   TALLER MOTORÁPIDO - GESTIÓN DE TALLER  ")
    print("==========================================")
    print("1. Registrar cliente")
    print("5. Salir")
    print("==========================================")

def main():
    datos = cargar_datos()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            registrar_cliente(datos)
        elif opcion == "5":
            print("Cerrando el sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()