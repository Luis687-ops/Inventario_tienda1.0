from servicios.inventario import Inventario
from modelos.producto import Producto


def mostrar_menu():
    print("\n===== SISTEMA DE GESTIÓN DE INVENTARIOS =====")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Listar inventario")
    print("6. Salir")


def main():
    # Se inicializa el inventario (carga automática desde archivo)
    inventario = Inventario()

    print("\n📦 Sistema de Inventarios iniciado correctamente.")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        # OPCIÓN 1: AÑADIR PRODUCTO
        if opcion == "1":
            try:
                id_producto = int(input("Ingrese ID del producto: "))
                nombre = input("Ingrese nombre del producto: ")
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))

                producto = Producto(id_producto, nombre, cantidad, precio)
                inventario.agregar_producto(producto)

            except ValueError:
                print("❌ Error: ingrese valores numéricos válidos.")

        # OPCIÓN 2: ELIMINAR PRODUCTO
        elif opcion == "2":
            try:
                id_producto = int(input("Ingrese el ID del producto a eliminar: "))
                inventario.eliminar_producto(id_producto)

            except ValueError:
                print("❌ Error: el ID debe ser un número entero.")

        # OPCIÓN 3: ACTUALIZAR PRODUCTO
        elif opcion == "3":
            try:
                id_producto = int(input("Ingrese el ID del producto: "))

                cantidad = input("Nueva cantidad (dejar vacío si no desea cambiarla): ")
                precio = input("Nuevo precio (dejar vacío si no desea cambiarlo): ")

                nueva_cantidad = int(cantidad) if cantidad else None
                nuevo_precio = float(precio) if precio else None

                inventario.actualizar_producto(
                    id_producto,
                    nueva_cantidad,
                    nuevo_precio
                )

            except ValueError:
                print("❌ Error: valores inválidos.")

        # OPCIÓN 4: BUSCAR PRODUCTO
        elif opcion == "4":
            nombre = input("Ingrese el nombre a buscar: ")
            resultados = inventario.buscar_por_nombre(nombre)

            if resultados:
                print("\n🔎 Resultados encontrados:")
                for p in resultados:
                    print(
                        f"ID: {p.get_id()} | "
                        f"Nombre: {p.get_nombre()} | "
                        f"Cantidad: {p.get_cantidad()} | "
                        f"Precio: ${p.get_precio()}"
                    )
            else:
                print("❌ No se encontraron productos.")

        # OPCIÓN 5: LISTAR INVENTARIO
        elif opcion == "5":
            inventario.mostrar_todos()

        # OPCIÓN 6: SALIR
        elif opcion == "6":
            print("\n👋 Saliendo del sistema. ¡Hasta luego!")
            break

        else:
            print("❌ Opción inválida. Intente nuevamente.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()