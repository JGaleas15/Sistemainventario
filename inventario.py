import os
from producto import Producto
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()
    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()

            with open(self.archivo, "r") as f:
                for linea in f:
                    try:
                        producto = Producto.from_string(linea)
                        self.productos.append(producto)
                    except Exception:
                        print("⚠ Línea corrupta ignorada:", linea)
        except PermissionError:
            print("x No tienes permisos para leer el archivo.")
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos:
                    f.write(producto.to_string() + "\n")
            print("Inventario guardado correctamente.")
        except PermissionError:
            print("x No tienes permisos para escribir en el archivo.")
    def añadir_producto(self, producto):
        self.productos.append(producto)
        self.guardar_en_archivo()
    def eliminar_producto(self, id_producto):
        self.productos = [p for p in self.productos if p.id_producto != id_producto]
        self.guardar_en_archivo()
    def actualizar_producto(self, id_producto, nuevo_precio, nueva_cantidad):
        for producto in self.productos:
            if producto.id_producto == id_producto:
                producto.precio = float(nuevo_precio)
                producto.cantidad = int(nueva_cantidad)
                break
        self.guardar_en_archivo()
    def mostrar_productos(self):
        for producto in self.productos:
            print(f"ID: {producto.id_producto} | Nombre: {producto.nombre} | Precio: {producto.precio} | Cantidad: {producto.cantidad}")