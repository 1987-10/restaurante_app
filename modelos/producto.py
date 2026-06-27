class Producto:
    """Clase que representa un plato, bebida o producto disponible en el restaurante."""
    
    def __init__(self, nombre: str, precio: float, categoria: str, disponible: bool):
        self.nombre: str = nombre
        self.precio: float = precio
        self.categoria: str = categoria
        self.disponible: bool = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"