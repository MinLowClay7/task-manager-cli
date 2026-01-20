from services.task_service import (
    create_task,
    list_tasks,
    update_task,
    delete_task
)
from storage.task_repository import load_tasks, save_tasks

def show_menu():
    print("\n--- TASK MANAGER ---")
    print("1. Crear tarea")
    print("2. Listar tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

def main():
    tasks = load_tasks()

    while True:
        show_menu()
        option = input("Seleccione una opción: ")

        try:
            if option == "1":
                title = input("Título: ")
                description = input("Descripción (opcional): ")
                create_task(tasks, title, description)
                save_tasks(tasks)
                print("Tarea creada correctamente.")

            elif option == "2":
                list_tasks(tasks)

            elif option == "3":
                task_id = int(input("ID de la tarea: "))
                update_task(tasks, task_id, completed=True)
                save_tasks(tasks)
                print("Tarea actualizada.")

            elif option == "4":
                task_id = int(input("ID de la tarea: "))
                delete_task(tasks, task_id)
                save_tasks(tasks)
                print("Tarea eliminada.")

            elif option == "5":
                save_tasks(tasks)
                print("Saliendo del sistema.")
                break

            else:
                print("Opción inválida.")

        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
