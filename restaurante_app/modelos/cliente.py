from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    correo: str
    id_cliente: str  

    def mostrar_informacion(self) -> str:
        return f"Cliente: {self.nombre} | ID: {self.id_cliente} | Correo: {self.correo}"