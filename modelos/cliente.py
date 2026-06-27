class Cliente:
    """Clase que representa a una persona registrada en el restaurante."""
    
    def __init__(self, nombre_completo: str, id_cliente: int, correo_electronico: str, es_frecuente: bool):
        self.nombre_completo: str = nombre_completo
        self.id_cliente: int = id_cliente
        self.correo_electronico: str = correo_electronico
        self.es_frecuente: bool = es_frecuente

    def __str__(self) -> str:
        tipo_cliente = "Frecuente" if self.es_frecuente else "Regular"
        return f"Cliente [{self.id_cliente}]: {self.nombre_completo} | Email: {self.correo_electronico} | Tipo: {tipo_cliente}"