"""
============================================================
Módulo: directorio_csv_pandas.py
Autor: Tu Nombre
Fecha: Octubre 2025
Descripción:
    Sistema para gestionar un directorio de aprendices usando
    pandas como base de datos en memoria y un archivo CSV para
    persistencia. Permite crear, leer y actualizar aprendices.
============================================================
"""

import pandas as pd
import os

# ------------------ CONFIGURACIÓN ------------------
ARCHIVO = "directorio_aprendices.csv"
CAMPOS = ["nombre", "apellido", "direccion", "telefono", "ficha"]

# ------------------ FUNCIONES ------------------


def cargar_datos() -> pd.DataFrame:
    """
    Carga los datos desde el archivo CSV en un DataFrame de pandas.
    Si el archivo no existe, devuelve un DataFrame vacío.
    """
    if os.path.exists(ARCHIVO):
        return pd.read_csv(ARCHIVO)
    else:
        return pd.DataFrame(columns=CAMPOS)


def guardar_datos(df: pd.DataFrame) -> None:
    """
    Guarda el DataFrame completo en el archivo CSV.
    """
    df.to_csv(ARCHIVO, index=False, encoding="utf-8")
    print("Datos guardados correctamente.\n")


def crear_aprendiz(df: pd.DataFrame) -> pd.DataFrame:
    """
    Crea un nuevo registro de aprendiz y lo agrega al DataFrame.
    """
    nuevo = {campo: input(f"Ingrese {campo}: ").strip() for campo in CAMPOS}
    df = pd.concat([df, pd.DataFrame([nuevo])], ignore_index=True)
    print("Aprendiz agregado correctamente.\n")
    return df


def listar_aprendices(df: pd.DataFrame) -> None:
    """
    Muestra el contenido del DataFrame en formato tabular.
    """
    if df.empty:
        print("No hay registros en el directorio.\n")
    else:
        print("\nLISTADO DE APRENDICES:")
        print(df.to_string(index=False))
        print()


def actualizar_aprendiz(df: pd.DataFrame) -> pd.DataFrame:
    """
    Actualiza los datos de un aprendiz existente, buscándolo por nombre.
    """
    if df.empty:
        print("No hay datos para actualizar.")
        return df

    nombre = input("Ingrese el nombre del aprendiz a actualizar: ").strip()
    filtro = df["nombre"].str.lower() == nombre.lower()

    if filtro.any():
        print("\nDatos actuales:")
        print(df[filtro].to_string(index=False))
        print()
        for campo in CAMPOS:
            nuevo = input(f"Nuevo {campo} (deje vacío para mantener): ").strip()
            if nuevo:
                df.loc[filtro, campo] = nuevo
        print("Aprendiz actualizado correctamente.\n")
    else:
        print("Aprendiz no encontrado.\n")

    return df


def menu():
    """
    Menú principal del programa.
    """
    df = cargar_datos()

    while True:
        print("""
========= DIRECTORIO CSV (PANDAS) =========
1. Agregar aprendiz
2. Listar aprendices
3. Actualizar aprendiz
4. Guardar cambios
5. Salir
===========================================
""")
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            df = crear_aprendiz(df)
        elif opcion == "2":
            listar_aprendices(df)
        elif opcion == "3":
            df = actualizar_aprendiz(df)
        elif opcion == "4":
            guardar_datos(df)
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


# ------------------ EJECUCIÓN ------------------
if __name__ == "__main__":
    menu()
