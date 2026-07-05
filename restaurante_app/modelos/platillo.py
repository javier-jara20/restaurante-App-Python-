from modelos.producto import Producto


class Platillo(Producto):

    def __init__(self, nombre: str, precio: float, tipo: str):
        super().__init__(nombre, precio)
        self.tipo = tipo

    # Polimorfismo
    def mostrar_informacion(self):
        print("===== PLATILLO =====")
        print(f"Nombre: {self.nombre}")
        print(f"Tipo: {self.tipo}")
        print(f"Precio: ${self.obtener_precio()}")