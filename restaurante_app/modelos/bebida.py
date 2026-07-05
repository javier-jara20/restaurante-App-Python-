from modelos.producto import Producto


class Bebida(Producto):

    def __init__(self, nombre: str, precio: float, tamano: str):
        super().__init__(nombre, precio)
        self.tamano = tamano

    # Polimorfismo
    def mostrar_informacion(self):
        print("===== BEBIDA =====")
        print(f"Nombre: {self.nombre}")
        print(f"Tamaño: {self.tamano}")
        print(f"Precio: ${self.obtener_precio()}")