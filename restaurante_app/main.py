from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Crear platillos
platillo1 = Platillo("Hamburguesa", 5.50, "Comida rápida")
platillo2 = Platillo("Pizza", 8.00, "Comida rapida")
platillo3 = Platillo("salchipapa",2.50,"Comida rapida")
platillo4 = Platillo("ceviche", 6.50, "mariscos")

# Crear bebidas
bebida1 = Bebida("Coca Cola", 1.50, "500 ml")
bebida2 = Bebida("Jugo de Naranja", 2.00, "300 ml")
bebida3 = Bebida("Agua mineral", 1.25, "500 ml")
bebida4 = Bebida("batido de fresa", 2.50, "300 mL")
# Crear restaurante
restaurante = Restaurante()

# Agregar productos
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(platillo3)
restaurante.agregar_producto(platillo4)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)
restaurante.agregar_producto(bebida3)
restaurante.agregar_producto(bebida4)


# Mostrar información
restaurante.mostrar_productos()