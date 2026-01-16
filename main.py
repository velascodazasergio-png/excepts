import agenda
import time
import sys


def menu():
    while True:
        try:
            print("===AGENDA DE CONTACTOS===")
            print("1. Agregar contacto")
            print("2. Ver contactos")
            print("3. Salir")

            opcion = int(input("Ingrese una opcion: "))

            if opcion == 1:
                agenda.agregar_contacto()
            elif opcion == 2:
                agenda.leer_contactos()
            elif opcion == 3:
                print("Saliendo de la agenda...")
                time.sleep(2)
                break
            else:
                print("Opcion no valida. Intente de nuevo.")
        except KeyboardInterrupt:
            print("Salida forzosa...")
            sys.exit()  # Salida limpia del programa
        except Exception as e:
            print(f"Ocurrio un error inesperado: {e}")


menu()
