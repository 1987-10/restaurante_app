from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def ejecutar_sistema() -> None:
    mi_restaurante = Restaurante("La Ruta Restobar")
    
    platillo1 = Producto("Seco de Pollo", 3.50, "Plato Fuerte", True)
    platillo2 = Producto("Jugo de Mora", 1.75, "Bebidas", True)
    platillo3 = Producto("Torta de Tres Leches", 1.50, "Postres", False)
    
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(platillo3)
    
    cliente1 = Cliente("Nicolas Ayala", 1001, "nico.ayala@email.com", True)
    cliente2 = Cliente("Cecilia Arevalo", 1002, "ceci.arevalo@email.com", False)
    
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)
    
    mi_restaurante.mostrar_menu_productos()
    mi_restaurante.mostrar_registro_clientes()

if __name__ == "__main__":
    ejecutar_sistema()