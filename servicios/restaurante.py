from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Clase encargada de administrar las listas de productos y clientes registrados."""
    
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante: str = nombre_restaurante
        self.lista_productos: list = []
        self.lista_clientes: list = []

    def agregar_producto(self, producto: Producto) -> None:
        """Método para añadir un objeto Producto a la lista."""
        self.lista_productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Método para añadir un objeto Cliente a la lista."""
        self.lista_clientes.append(cliente)

    def mostrar_menu_productos(self) -> None:
        """Muestra los productos en la consola usando el formato de su método __str__."""
        print(f"\n--- MENÚ DE {self.nombre_restaurante.upper()} ---")
        for producto in self.lista_productos:
            print(producto)

    def mostrar_registro_clientes(self) -> None:
        """Muestra los clientes registrados en la consola."""
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.lista_clientes:
            print(cliente)