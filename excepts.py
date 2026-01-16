"""
Ejercicio Propuesto
Ejercicio: Registro de contactos en archivos
Objetivo:
- Agregar contactos
- Guardarlos en TXT, CSV y JSON
- Leer contactos desde los archivos
"""

import csv
import json
import os


def agregar_contactos():
    print("\n------ AGREGAR NUEVO CONTACTO ---------")

    try:
        nombre = input("Ingrese el nombre del contacto: ").strip()
        telefono = input(f"Ingrese el telefono de {nombre}: ").strip()
        email = input(f"Ingrese el email de {nombre}: ").strip()

        if not nombre or not telefono:
            raise ValueError("El nombre y el telefono son obligatorios")

    except ValueError as ve:
        print(f"Error de validación: {ve}")
        return
    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
        return

    # Datos preparados
    linea_txt = f"{nombre},{telefono},{email}\n"
    lista_csv = [nombre, telefono, email]
    diccionario_obj = {
        "nombre": nombre,
        "telefono": telefono,
        "email": email
    }

    # ---------- Guardar en TXT ----------
    try:
        with open("contactos.txt", "a", encoding="utf-8") as archivo_txt:
            archivo_txt.write(linea_txt)
        print("Contacto guardado en TXT")
    except Exception as e:
        print(f"Ocurrió un error al guardar TXT: {e}")

    # ---------- Guardar en CSV ----------
    try:
        archivo_existe_csv = os.path.exists("contactos.csv")

        with open("contactos.csv", "a", newline="", encoding="utf-8") as archivo_csv:
            writer = csv.writer(archivo_csv)

            if not archivo_existe_csv:
                writer.writerow(["Nombre", "Telefono", "Email"])

            writer.writerow(lista_csv)

        print("Contacto guardado en CSV")
    except Exception as e:
        print(f"Ocurrió un error al guardar CSV: {e}")

    # ---------- Guardar en JSON ----------
    try:
        datos_actuales = []

        if os.path.exists("contactos.json"):
            with open("contactos.json", "r", encoding="utf-8") as archivo_json:
                try:
                    datos_actuales = json.load(archivo_json)
                except json.JSONDecodeError:
                    print("Advertencia: archivo JSON vacío o corrupto")

        datos_actuales.append(diccionario_obj)

        with open("contactos.json", "w", encoding="utf-8") as archivo_writer_json:
            json.dump(datos_actuales, archivo_writer_json, indent=4, ensure_ascii=False)

        print("Contacto guardado en JSON")
    except Exception as e:
        print(f"Ocurrió un error al guardar JSON: {e}")


def leer_contactos():
    print("\n-------- MOSTRANDO CONTACTOS ----------")

    # ---------- LEER TXT ----------
    print("\n--- TXT ---")
    try:
        with open("contactos.txt", "r", encoding="utf-8") as archivo_txt:
            print(archivo_txt.read())
    except FileNotFoundError:
        print("El archivo TXT no existe.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

    # ---------- LEER CSV ----------
    print("\n--- CSV ---")
    try:
        with open("contactos.csv", "r", encoding="utf-8") as archivo_csv:
            reader = csv.reader(archivo_csv)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("El archivo CSV no existe.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

    # ---------- LEER JSON ----------
    print("\n--- JSON ---")
    try:
        with open("contactos.json", "r", encoding="utf-8") as archivo_json:
            datos = json.load(archivo_json)
            for contacto in datos:
                print(contacto)
    except FileNotFoundError:
        print("El archivo JSON no existe.")
    except json.JSONDecodeError:
        print("Error al leer el archivo JSON.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")


# ----------- PROGRAMA PRINCIPAL -----------

while True:
    print("\n=== AGENDA DE CONTACTOS ===")
    print("1. Agregar contacto")
    print("2. Ver contactos")
    print("3. Salir")

    try:
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            agregar_contactos()
        elif opcion == 2:
            leer_contactos()
        elif opcion == 3:
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.")

    except ValueError:
        print("Debe ingresar un número.")
    except KeyboardInterrupt:
        print("\nSalida forzada.")
        break
