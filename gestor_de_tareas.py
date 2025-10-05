# Gestor de Tareas
# Jorge González

import json

TAREAS_FILE = "tareas.json"

# Cargar tareas desde archivo
def cargar_tareas():
    try:
        with open(TAREAS_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Guardar tareas en archivo
def guardar_tareas(tareas):
    with open(TAREAS_FILE, "w") as f:
        json.dump(tareas, f, indent=4)

def mostrar_tareas(tareas):
    if not tareas:
        print("No hay tareas registradas.")
    else:
        print("\n--- Tareas ---")
        for i, tarea in enumerate(tareas, 1):
            print(f"{i}. {tarea}")

def agregar_tarea(tareas):
    tarea = input("Ingrese la nueva tarea: ")
    tareas.append(tarea)
    guardar_tareas(tareas)
    print("Tarea agregada exitosamente.")

def eliminar_tarea(tareas):
    mostrar_tareas(tareas)
    if tareas:
        indice = int(input("Ingrese el número de la tarea a eliminar: "))
        if 1 <= indice <= len(tareas):
            eliminada = tareas.pop(indice-1)
            guardar_tareas(tareas)
            print(f"Tarea '{eliminada}' eliminada.")
        else:
            print("Número inválido.")

def gestor():
    tareas = cargar_tareas()
    while True:
        print("\n--- Gestor de Tareas ---")
        print("Opciones: mostrar, agregar, eliminar, salir")
        opcion = input("Ingrese una opción: ").lower()

        if opcion == "salir":
            print("¡Hasta luego!")
            break
        elif opcion == "mostrar":
            mostrar_tareas(tareas)
        elif opcion == "agregar":
            agregar_tarea(tareas)
        elif opcion == "eliminar":
            eliminar_tarea(tareas)
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    gestor()
