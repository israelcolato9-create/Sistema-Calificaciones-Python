# =========================================================
# PROYECTO: Gestión de Calificaciones de Estudiantes
# Lenguaje: Python
# =========================================================

import os  # Librería para manejar archivos y verificar si existen

# --- VARIABLES GLOBALES ---
MAX_ALUMNOS = 30          # Máximo de alumnos permitidos
nombres = []              # Lista para almacenar nombres de alumnos
notas = []                # Lista de listas: cada alumno tendrá 3 notas
nota_minima = 6.0         # Nota mínima configurable para aprobar

# --- FUNCIONES DE VALIDACIÓN ---

def validar_entero(mensaje):
    """Valida que el usuario ingrese un número entero positivo."""
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= 0:
                return numero
            else:
                print("Error: Debe ser un número positivo.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

def validar_nota(mensaje):
    """Valida que la nota esté entre 0 y 10 y sea un número válido."""
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 10:
                return nota
            else:
                print("Error: La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")

# --- FUNCIONES PRINCIPALES ---

def ingresar_alumnos():
    """Permite ingresar alumnos y sus 3 notas."""
    global nombres, notas
    cantidad = validar_entero("\n¿Cuántos alumnos desea ingresar? ")

    # Validar que no se exceda el límite máximo
    if len(nombres) + cantidad > MAX_ALUMNOS:
        print(f"Error: Se excede el límite de alumnos ({MAX_ALUMNOS}).")
        return

    # Registrar cada alumno con sus notas
    for i in range(cantidad):
        nombre = input(f"\nIngrese el nombre del alumno #{len(nombres)+1}: ")
        unidades = []
        for j in range(3):
            unidades.append(validar_nota(f"Ingrese la nota de la Unidad {j+1}: "))
        nombres.append(nombre)
        notas.append(unidades)

def mostrar_tabla_y_promedios():
    """Muestra una tabla estilo Excel con notas, promedio y estado (aprueba/reprueba)."""
    if not nombres:
        print("\nNo hay alumnos registrados.")
        return

    print("\n=== TABLA DE NOTAS Y PROMEDIOS ===")
    print("+-----------------+-------+-------+-------+-----------+-----------+")
    print("| {:15} | {:5} | {:5} | {:5} | {:9} | {:9} |".format("Nombre", "U1", "U2", "U3", "Promedio", "Estado"))
    print("+-----------------+-------+-------+-------+-----------+-----------+")

    # Calcular promedio y estado de cada alumno
    for i in range(len(nombres)):
        promedio = sum(notas[i]) / 3
        estado = "Aprueba" if promedio >= nota_minima else "Reprueba"
        print("| {:15} | {:5.2f} | {:5.2f} | {:5.2f} | {:9.2f} | {:9} |".format(
            nombres[i], notas[i][0], notas[i][1], notas[i][2], promedio, estado))

    print("+-----------------+-------+-------+-------+-----------+-----------+")

def mostrar_promedio_clase_por_unidad():
    """Muestra el promedio de toda la clase por cada unidad."""
    if not nombres:
        print("\nNo hay alumnos registrados.")
        return

    print("\n=== PROMEDIO DE LA CLASE POR UNIDAD ===")
    print("+---------+-----------+")
    print("| {:7} | {:9} |".format("Unidad", "Promedio"))
    print("+---------+-----------+")

    # Calcular promedio por cada unidad
    for j in range(3):
        promedio = sum(nota[j] for nota in notas) / len(nombres)
        print("| {:7d} | {:9.2f} |".format(j+1, promedio))

    print("+---------+-----------+")

def guardar_archivo():
    """Guarda los datos en un archivo notas.txt."""
    try:
        with open("notas.txt", "w") as archivo:
            archivo.write(str(len(nombres)) + "\n")
            archivo.write(str(nota_minima) + "\n")
            for i in range(len(nombres)):
                archivo.write(nombres[i] + "\n")
                archivo.write(" ".join(map(str, notas[i])) + "\n")
        print("Datos guardados exitosamente en notas.txt.")
    except Exception as e:
        print("Error al guardar el archivo:", e)

def cargar_archivo():
    """Carga los datos desde notas.txt si existe, de lo contrario inicia vacío."""
    global nombres, notas, nota_minima
    if not os.path.exists("notas.txt"):
        print("No se encontró archivo previo. Iniciando sistema vacío...")
        return
    try:
        with open("notas.txt", "r") as archivo:
            cantidad = int(archivo.readline().strip())
            nota_minima = float(archivo.readline().strip())
            nombres = []
            notas = []
            for _ in range(cantidad):
                nombre = archivo.readline().strip()
                unidades = list(map(float, archivo.readline().strip().split()))
                nombres.append(nombre)
                notas.append(unidades)
        print("Datos cargados exitosamente desde notas.txt.")
    except Exception as e:
        print("Error al cargar el archivo:", e)

# --- PROGRAMA PRINCIPAL ---
def main():
    """Menú principal del sistema de calificaciones."""
    global nota_minima
    cargar_archivo()

    opcion = -1
    while opcion != 6:
        print("\n=== SISTEMA DE CALIFICACIONES (UFG) ===")
        print("1. Ingresar Estudiantes y Notas")
        print("2. Mostrar Tabla y Promedios")
        print("3. Mostrar Promedio de la Clase por Unidad")
        print("4. Guardar Datos (TXT)")
        print("5. Configurar Nota Mínima de Aprobación")
        print("6. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            opcion = -1

        # Ejecución de la opción seleccionada
        if opcion == 1:
            ingresar_alumnos()
        elif opcion == 2:
            mostrar_tabla_y_promedios()
        elif opcion == 3:
            mostrar_promedio_clase_por_unidad()
        elif opcion == 4:
            guardar_archivo()
        elif opcion == 5:
            nota_minima = validar_nota("Ingrese nueva nota mínima de aprobación: ")
            print("Nota mínima actualizada a", nota_minima)
        elif opcion == 6:
            print("Saliendo del sistema... ¡Nos vemos!")
        else:
            print("Error: Opción no válida.")

# Punto de entrada del programa
if __name__ == "__main__":
    main()
