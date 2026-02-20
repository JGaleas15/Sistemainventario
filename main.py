from inventario import Inventario
from producto import Producto
def menu():
    inventario = Inventario()
    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Añadir producto")
        print("2. Mostrar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")
        try:
            if opcion == "1":
                id_p = input("ID: ")
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                producto = Producto(id_p, nombre, precio, cantidad)
                inventario.añadir_producto(producto)
                print("Producto añadido correctamente.")
            elif opcion == "2":
                inventario.mostrar_productos()
            elif opcion == "3":
                id_p = input("ID del producto: ")
                precio = float(input("Nuevo precio: "))
                cantidad = int(input("Nueva cantidad: "))
                inventario.actualizar_producto(id_p, precio, cantidad)
                print("Producto actualizado correctamente.")
            elif opcion == "4":
                id_p = input("ID del producto: ")
                inventario.eliminar_producto(id_p)
                print("Producto eliminado correctamente.")
            elif opcion == "5":
                print("Saliendo...")
                break
            else:
                print("x Opción inválida.")
        except ValueError:
            print("x Error: Datos inválidos.")
if __name__ == "__main__":
    menu()