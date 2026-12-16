from modulos.persistencia import cargar_datos

def mostrar_menu():
    print("\n==========================================")
    print("   TALLER MOTORÁPIDO - GESTIÓN DE TALLER  ")
    print("==========================================")
    print("5. Salir")
    print("==========================================")

def main():
    datos = cargar_datos()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "5":
            print("Cerrando el sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()