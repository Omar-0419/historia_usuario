from servicios import *
from archivos import *

inventario = []
ejecutando = True

while ejecutando:
    print("\n--- MENÚ ---")
    print("1. Agregar")
    print("2. Mostrar")
    print("3. Buscar")
    print("4. Actualizar")
    print("5. Eliminar")
    print("6. Estadísticas")
    print("7. Guardar CSV")
    print("8. Cargar CSV")
    print("9. Salir")

    try:
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad: "))

            if precio < 0 or cantidad < 0:
                print("Valores inválidos.")
                continue

            agregar_producto(inventario, nombre, precio, cantidad)

        elif opcion == 2:
            mostrar_inventario(inventario)

        elif opcion == 3:
            nombre = input("Buscar producto: ")
            p = buscar_producto(inventario, nombre)
            print(p if p else "No encontrado.")

        elif opcion == 4:
            nombre = input("Producto a actualizar: ")
            precio = input("Nuevo precio (Enter para omitir): ")
            cantidad = input("Nueva cantidad (Enter para omitir): ")

            actualizar_producto(
                inventario,
                nombre,
                float(precio) if precio else None,
                int(cantidad) if cantidad else None
            )

        elif opcion == 5:
            nombre = input("Producto a eliminar: ")
            eliminar_producto(inventario, nombre)

        elif opcion == 6:
            stats = calcular_estadisticas(inventario)

            if stats:
                print("\n--- ESTADÍSTICAS ---")
                print(f"Unidades totales: {stats['unidades_totales']}")
                print(f"Valor total: {stats['valor_total']}")
                print(f"Más caro: {stats['producto_mas_caro']}")
                print(f"Mayor stock: {stats['producto_mayor_stock']}")
            else:
                print("Inventario vacío.")

        elif opcion == 7:
            ruta = input("Ruta del archivo: ")
            guardar_csv(inventario, ruta)

        elif opcion == 8:
            ruta = input("Ruta del archivo: ")
            nuevos = cargar_csv(ruta)

            if nuevos:
                decision = input("¿Sobrescribir inventario? (S/N): ").upper()

                if decision == "S":
                    inventario = nuevos
                else:
                    for nuevo in nuevos:
                        existente = buscar_producto(inventario, nuevo["nombre"])

                        if existente:
                            existente["cantidad"] += nuevo["cantidad"]
                            existente["precio"] = nuevo["precio"]
                        else:
                            inventario.append(nuevo)

        elif opcion == 9:
            print("Saliendo...")
            ejecutando = False

        else:
            print("Opción inválida.")

    except ValueError:
        print("Entrada inválida.")
    except Exception as e:
        print(f"Error inesperado: {e}")