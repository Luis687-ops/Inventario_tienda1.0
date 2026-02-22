from modelos.producto import Producto


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        """
        Constructor de la clase Inventario.
        Inicializa la lista de productos y carga la información
        desde el archivo de texto.
        """
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """
        Carga los productos almacenados en el archivo de texto.
        Maneja excepciones si el archivo no existe o no puede leerse.
        """
        try:
            with open(self.archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    datos = linea.strip().split(",")

                    # Verifica que la línea tenga el formato correcto
                    if len(datos) == 4:
                        producto = Producto(
                            int(datos[0]),     # ID
                            datos[1],           # Nombre
                            int(datos[2]),     # Cantidad
                            float(datos[3])    # Precio
                        )
                        self.productos.append(producto)

            print("📂 Inventario cargado correctamente desde el archivo.")

        except FileNotFoundError:
            # Si el archivo no existe, se crea automáticamente
            open(self.archivo, "w").close()
            print("📁 Archivo de inventario creado automáticamente.")

        except PermissionError:
            print("❌ Error: no se tienen permisos para leer el archivo.")

        except Exception as e:
            print("❌ Error inesperado al cargar el inventario:", e)

    def guardar_en_archivo(self):
        """
        Guarda todos los productos actuales en el archivo de texto.
        Se ejecuta después de cada modificación del inventario.
        """
        try:
            with open(self.archivo, "w", encoding="utf-8") as archivo:
                for p in self.productos:
                    archivo.write(
                        f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n"
                    )
            return True

        except PermissionError:
            print("❌ Error: no se puede escribir en el archivo.")
            return False

        except Exception as e:
            print("❌ Error inesperado al guardar el archivo:", e)
            return False

    def agregar_producto(self, producto):
        """
        Agrega un nuevo producto al inventario.
        Valida que el ID no esté repetido.
        """
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("❌ Error: el ID del producto ya existe.")
                return

        self.productos.append(producto)

        if self.guardar_en_archivo():
            print("✅ Producto agregado y guardado en el archivo.")

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto del inventario usando su ID.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)

                if self.guardar_en_archivo():
                    print("✅ Producto eliminado del archivo.")
                return

        print("❌ Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza la cantidad y/o el precio de un producto existente.
        """
        for p in self.productos:
            if p.get_id() == id_producto:

                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)

                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)

                if self.guardar_en_archivo():
                    print("✅ Producto actualizado en el archivo.")
                return

        print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        """
        Busca productos por nombre permitiendo coincidencias parciales.
        """
        resultados = []

        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)

        return resultados

    def mostrar_todos(self):
        """
        Muestra todos los productos registrados en el inventario.
        """
        if not self.productos:
            print("📦 El inventario está vacío.")
            return

        for p in self.productos:
            print(
                f"ID: {p.get_id()} | "
                f"Nombre: {p.get_nombre()} | "
                f"Cantidad: {p.get_cantidad()} | "
                f"Precio: ${p.get_precio()}"