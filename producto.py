class Producto:
    def __init__(self, id_producto, nombre, precio, cantidad):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = float(precio)
        self.cantidad = int(cantidad)

    def to_string(self):
        return f"{self.id_producto},{self.nombre},{self.precio},{self.cantidad}"

    @staticmethod
    def from_string(linea):
        datos = linea.strip().split(",")
        return Producto(datos[0], datos[1], datos[2], datos[3])